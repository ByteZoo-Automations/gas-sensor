import { deviceEndpoints, numeric, enumLookup, identify, setupConfigureForBinding } from "zigbee-herdsman-converters/lib/modernExtend";

// Constants
const SENSOR_ICON = 'mdi:gauge';
const LEVEL_ICON = 'mdi:traffic-light';
const THRESHOLD_ICON = 'mdi:tune-variant';
const endpointMapping = { reading: 1, status: 2, voltage: 3, amber: 4, red: 5 };  // the endpoint names also suffix the properties
const levelLookup = { Green: 0, Amber: 1, Red: 2, Warmup: 3, Fault: 4 };

// The modern extends take no 'homeassistant' argument yet, so set the Home Assistant icon on the exposes themselves
const withIcon = (extend, icon) => {
    for (const expose of extend.exposes) {
        expose.withHomeAssistant({ icon: icon });
    }
    return extend;
};

// Sensor reading: the module output as a percentage of its own supply (Analog Input, endpoint 1)
const sensorReading = withIcon(numeric({
    name: 'sensor',
    cluster: 'genAnalogInput',
    attribute: 'presentValue',
    label: 'Sensor',
    description: 'Module output as a percentage of its supply; it rises with the gas concentration',
    endpointNames: ['reading'],
    unit: '%',
    precision: 1,
    access: 'STATE_GET',
    reporting: {
        min: 0,
        max: 60,
        change: 1
    },
}), SENSOR_ICON);

// Level: the device's Green / Amber / Red decision (Multistate Input, endpoint 2, the only cluster of its kind, so its property
// keeps the plain name 'level' through multiEndpointSkip).
// The device reports the level itself, on every change and once a minute, straight to the coordinator, so no reporting is
// configured from Zigbee2MQTT's side (the present value is reportable, should a coordinator want to configure it).
const level = withIcon(enumLookup({
    name: 'level',
    lookup: levelLookup,
    cluster: 'genMultistateInput',
    attribute: 'presentValue',
    description: 'Green, Amber or Red against the thresholds; Warmup for 3 minutes after power-up; Fault when no sensor module is connected',
    access: 'STATE_GET',
    reporting: false,
}), LEVEL_ICON);

// Supply voltage: the module supply, which the heater needs between 4.9 and 5.25 V (Analog Input, endpoint 3)
const supplyVoltage = numeric({
    name: 'supply',
    cluster: 'genAnalogInput',
    attribute: 'presentValue',
    label: 'Supply',
    description: 'Module supply voltage; the sensor heater needs 4.9-5.25 V',
    endpointNames: ['voltage'],
    unit: 'V',
    precision: 2,
    access: 'STATE_GET',
    entityCategory: 'diagnostic',
    reporting: {
        min: 0,
        max: 60,
        change: 0.05
    },
});

// Thresholds: settable, kept by the device across power cycles (Analog Output, endpoints 4 and 5).
// The device reports a threshold itself when it is set, when it corrects a rejected value and after a join, so no reporting
// is configured here either (this present value is reportable as well).
const thresholds = withIcon(numeric({
    name: 'threshold',
    cluster: 'genAnalogOutput',
    attribute: 'presentValue',
    label: 'Threshold',
    description: 'Level threshold in percent of the module supply: Amber at or above the amber value, Red at or above the red value, each with 3% hysteresis on the way down; amber must stay below red',
    endpointNames: ['amber', 'red'],
    unit: '%',
    valueMin: 1,
    valueMax: 100,
    valueStep: 0.1,
    precision: 1,
    access: 'ALL',
    entityCategory: 'config',
    reporting: false,
}), THRESHOLD_ICON);

// Bind the level and threshold clusters to the coordinator as well (the reporting configuration binds the two measurements).
// The reports the device sends on its own are addressed to the coordinator and need no binding; with these bindings the
// stack's attribute reporting of the two clusters, which reports a change by default, reaches Zigbee2MQTT too.
const bindings = {
    configure: [
        setupConfigureForBinding('genMultistateInput', 'input', ['status']),
        setupConfigureForBinding('genAnalogOutput', 'input', ['amber', 'red']),
    ],
    isModernExtend: true,
};

// Zigbee2MQTT names a Home Assistant entity "<label> <endpoint name>" and knows no device or state class for these names;
// give the entities their manual names and let Home Assistant keep statistics for the two measurements
const haEntityOverrides = {
    'Sensor reading': { state_class: 'measurement' },
    'Supply voltage': { device_class: 'voltage', state_class: 'measurement' },
    'Threshold amber': { name: 'Amber threshold' },
    'Threshold red': { name: 'Red threshold' },
};
const overrideHaDiscoveryPayload = (payload) => {
    const override = typeof payload.name === 'string' ? haEntityOverrides[payload.name] : undefined;
    if (override) {
        Object.assign(payload, override);
    }
};

// Default Export
export default {
    zigbeeModel: ["GasSensor"],
    model: "GasSensor",
    vendor: "ByteZoo.com",
    description: "Gas Sensor Zigbee Device",
    meta: {
        overrideHaDiscoveryPayload: overrideHaDiscoveryPayload,
    },
    extend: [
        deviceEndpoints({ endpoints: endpointMapping, multiEndpointSkip: ['level'] }),
        sensorReading,
        level,
        supplyVoltage,
        thresholds,
        bindings,
        identify(),  // Identify button and identify_timeout; the device chases its LEDs, any endpoint accepts the command
    ],
};
