from enum import Enum

from zigpy.zcl.clusters.general import AnalogInput, AnalogOutput, MultistateInput
from zha.application import EntityPlatform, EntityType
from zha.application.platforms.sensor.device_class import SensorDeviceClass, SensorStateClass
from zha.units import PERCENTAGE, UnitOfElectricPotential
from zhaquirks.builder import QuirkBuilder
from zhaquirks.builder.metadata import ReportingConfig

# ZHA quirk (v2) for the Gas Sensor Zigbee Device

MANUFACTURER = "ByteZoo.com"
MODEL = "GasSensor"
SENSOR_ENDPOINT = 1
LEVEL_ENDPOINT = 2
SUPPLY_ENDPOINT = 3
THRESHOLD_ENDPOINTS = {"amber": 4, "red": 5}
THRESHOLD_MIN = 1
THRESHOLD_MAX = 100
THRESHOLD_STEP = 0.1
MEASUREMENT_REPORTING = ReportingConfig(min_interval=0, max_interval=60, reportable_change=1)
SUPPLY_REPORTING = ReportingConfig(min_interval=0, max_interval=60, reportable_change=0.05)
THRESHOLD_REPORTING = ReportingConfig(min_interval=0, max_interval=900, reportable_change=1)


class Level(Enum):
    """Level reported by the device (Multistate Input present value)."""

    Green = 0
    Amber = 1
    Red = 2
    Warmup = 3
    Fault = 4


# Translation keys of the entities defined by this quirk
ENTITY_TRANSLATION_KEYS: set[str] = set()


def is_default_entity(entity) -> bool:
    """Return whether the entity is one of the generic ZHA entities (not defined by this quirk).

    prevent_default_entity_creation() also removes the entities this quirk adds on the same endpoint and cluster
    unless it is given this filter, which keeps every entity registered through entity_key().
    """
    return getattr(entity, "translation_key", None) not in ENTITY_TRANSLATION_KEYS


def entity_key(translation_key: str) -> str:
    """Register and return the translation key of an entity defined by this quirk."""
    ENTITY_TRANSLATION_KEYS.add(translation_key)
    return translation_key


builder = QuirkBuilder(MANUFACTURER, MODEL).friendly_name(model="Gas Sensor", manufacturer=MANUFACTURER)

# Sensor reading: the module output as a percentage of its own supply (replaces the generic ZHA Analog input sensor)
builder = builder.prevent_default_entity_creation(
    endpoint_id=SENSOR_ENDPOINT, cluster_id=AnalogInput.cluster_id, function=is_default_entity
).sensor(
    AnalogInput.AttributeDefs.present_value.name,
    AnalogInput.cluster_id,
    endpoint_id=SENSOR_ENDPOINT,
    suggested_display_precision=1,
    entity_type=EntityType.STANDARD,
    state_class=SensorStateClass.MEASUREMENT,
    unit=PERCENTAGE,
    reporting_config=MEASUREMENT_REPORTING,
    translation_key=entity_key("sensor_reading"),
    fallback_name="Sensor reading",
)

# Level: the device's Green / Amber / Red decision, plus Warmup and Fault. The ESP Zigbee stack declares the Multistate Input
# present value non-reportable, so the configure-reporting step fails harmlessly; the reporting configuration still binds the
# cluster, which the device's own level reports need.
builder = builder.prevent_default_entity_creation(
    endpoint_id=LEVEL_ENDPOINT, cluster_id=MultistateInput.cluster_id, function=is_default_entity
).enum(
    MultistateInput.AttributeDefs.present_value.name,
    Level,
    MultistateInput.cluster_id,
    endpoint_id=LEVEL_ENDPOINT,
    entity_platform=EntityPlatform.SENSOR,
    entity_type=EntityType.STANDARD,
    reporting_config=MEASUREMENT_REPORTING,
    translation_key=entity_key("level"),
    fallback_name="Level",
)

# Supply voltage: the module supply, which the heater needs between 4.9 and 5.25 V
builder = builder.prevent_default_entity_creation(
    endpoint_id=SUPPLY_ENDPOINT, cluster_id=AnalogInput.cluster_id, function=is_default_entity
).sensor(
    AnalogInput.AttributeDefs.present_value.name,
    AnalogInput.cluster_id,
    endpoint_id=SUPPLY_ENDPOINT,
    suggested_display_precision=2,
    entity_type=EntityType.DIAGNOSTIC,
    device_class=SensorDeviceClass.VOLTAGE,
    state_class=SensorStateClass.MEASUREMENT,
    unit=UnitOfElectricPotential.VOLT,
    reporting_config=SUPPLY_REPORTING,
    translation_key=entity_key("supply_voltage"),
    fallback_name="Supply voltage",
)

# Thresholds: settable, kept by the device across power cycles (amber must stay below red). The reporting configuration
# also binds the cluster, so that the device can report a value it corrected (rejected write) and the saved values after a join.
for name, endpoint_id in THRESHOLD_ENDPOINTS.items():
    builder = builder.prevent_default_entity_creation(
        endpoint_id=endpoint_id, cluster_id=AnalogOutput.cluster_id, function=is_default_entity
    ).number(
        AnalogOutput.AttributeDefs.present_value.name,
        AnalogOutput.cluster_id,
        endpoint_id=endpoint_id,
        min_value=THRESHOLD_MIN,
        max_value=THRESHOLD_MAX,
        step=THRESHOLD_STEP,
        unit=PERCENTAGE,
        entity_type=EntityType.CONFIG,
        reporting_config=THRESHOLD_REPORTING,
        translation_key=entity_key(f"{name}_threshold"),
        fallback_name=f"{name.capitalize()} threshold",
    )
builder.add_to_registry()
