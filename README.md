# Gas Sensor Zigbee Device

The Gas Sensor is a small Zigbee air monitor built around an MQ-series gas sensor, the inexpensive metal-can sensor found in electronics kits. It reads the sensor's output, turns it into a Green / Amber / Red level against two thresholds you set, shows the level on three LEDs and reports both to your Zigbee network. With the MQ-135 it watches general air quality; the MQ-3 (alcohol), MQ-4 (methane) and MQ-6 (LPG) fit the same board, so one design covers several gases.

> [!WARNING]
> MQ sensors are uncalibrated hobby parts. The device adds information about the air; it is not a safety device and does not replace a certified gas, smoke or carbon monoxide alarm.

![Figure 1 (Gas Sensor Zigbee Device)](./Images/Plug-In%20Build%20-%202.jpg)

## Description

The device is a Seeed Studio XIAO ESP32-C6 module on a small custom carrier board, with an off-the-shelf MQ sensor module and three 5 mm LEDs in red, amber and green. The XIAO runs the Zigbee radio and the firmware; the carrier board scales the module's output and its 5 V supply down for the XIAO's inputs, and the device reads the sensor as a percentage of that supply. It is powered through the XIAO's USB-C port from any 5 V USB adapter that supplies 1 A or more. The same board can be built in two ways:

* Plug-In Build: The MQ module plugs into a socket on the carrier board, and board and module share one 3D-printed enclosure (Figure 1).
* Cable Build: A right-angle header takes the place of the socket, and a short jumper cable runs to the MQ module in its own small enclosure, so the sensor can sit where the gas would gather, high on a wall for methane or low near the floor for LPG, while the controller stays by the outlet.

Both enclosures come in a desk version and a wall-mount version. Everything needed to build the device is in this repository: the [Gerber files](./Gerbers) for the circuit board, the [print files](./Parts) for the enclosures, the [prebuilt firmware](./Binaries), the [Home Assistant and Zigbee2MQTT definitions](./Integrations), and the [assembly diagram and the board polarity guide](./Guides). The files are firmware version 1.0.1 and revision E of the circuit board. The design sources of the circuit board and the enclosures and the source code of the firmware are not included.

## Features

In your smart home software the Gas Sensor appears as three readings and two settings:

* Sensor reading: The module output as a percentage of its supply. It rises with the gas concentration, and it is the value to watch when tuning the thresholds.
* Level: `Green`, `Amber` or `Red` against the thresholds, `Warmup` for the first three minutes after power-up while the sensor heater comes up to temperature, and `Fault` when no sensor module is connected.
* Supply voltage: The module supply, as a health check. The heater needs 4.9 to 5.25 V, and a long cable or a weak adapter shows up here.
* Amber threshold and Red threshold: The two points, in percent, at which the level turns `Amber` and `Red`. The level drops back only 3 % below each threshold, so it does not flicker around the limit. The device keeps both across power cycles; the defaults are 30 % and 50 %.

The readings are reported on change and at least once a minute. The three LEDs show the level on the device itself: steady green, amber or red, blinking amber during the warm-up and blinking red on a fault. An indicator LED blinks until the device has joined a Zigbee network, the `Identify` function of Home Assistant and Zigbee2MQTT chases the three LEDs, and the XIAO's `BOOT` button pairs the device with a different network and restores the default thresholds.

## Benefits

* A verdict, not just a number: Many gas sensors deliver a raw value and leave the interpretation to you. This device decides Green, Amber or Red on the board, with thresholds set for your sensor and your room, and shows the verdict on its LEDs even when the smart home is down.
* One board, several gases: The MQ-135, MQ-3, MQ-4 and MQ-6 modules share the same pins, so the same carrier board, enclosure and firmware watch air quality, alcohol vapor, natural gas or LPG. Only the thresholds change.
* Tuned from the couch: The thresholds are set from Zigbee2MQTT or Home Assistant and stored on the device, with no reflashing and no fiddling with the trim pot on the module, which only sets its unused alarm pin.
* Local and private: Zigbee needs no Wi-Fi, no cloud account and no app. The device keeps working when the internet is down, and nothing about your home leaves the house.
* Easy to automate: The level is a plain sensor in your smart home, so a change to `Amber` or `Red` can start a fan, flash an RGB LED Stick or send a notification with the automations you already use. The only additions are a small [converter file](./Integrations/Gas_Sensor.mjs) for Zigbee2MQTT or a [quirk file](./Integrations/Gas_Sensor.py) for Home Assistant, both in this repository.
* Honest about itself: The supply voltage tells you when a cable is too long or an adapter too weak for the heater, and the `Fault` level tells you when the module has come loose, instead of reporting clean air.
* Good for your network: The device is mains powered and acts as a Zigbee router, relaying traffic for battery-powered sensors nearby and extending the reach of your network.
* Affordable and undemanding: It is built from a XIAO module, a sensor module from a common MQ kit, a dozen small parts, three LEDs, a small circuit board and one or two 3D-printed cases, and it runs from a 1 A USB adapter.

## Usage

* Kitchen with a gas stove: With an MQ-4 module, mounted high because natural gas is lighter than air, the device can notice a burner left on without a flame or a leaking fitting. An `Amber` level can flash an RGB LED Stick before `Red` sends everyone a message.
* Gas bottles and LPG: With an MQ-6 module near the floor of a garage, boiler room, caravan or boat, where LPG collects, the device watches the bottle and its hose.
* Stale air and fumes: With the MQ-135, the device reacts to cooking fumes, cleaning agents, solvents and smoke, so an automation can run the extractor fan or open a motorized window in the kitchen or the room with the 3D printer.
* Workshop and hobby room: With the MQ-135 or the MQ-3, the device picks up solvent and alcohol vapor from paints, cleaners and glue, and the Cable Build puts the sensor next to the workbench while the controller stays by the outlet.
* Trend and learning: Watch the `Sensor reading` in the history of your smart home to see how the air changes through the day, then set the thresholds to match what you learn. The reading, not the level, is what teaches you about your sensor.
* Visual status: The three LEDs make the device a traffic light for the room, with no screen needed: green is normal, amber is "open a window", red is "act now".
* Not a gas alarm: The device is a hobby monitor, not a certified detector. Use it next to the gas, smoke and carbon monoxide alarms your home needs, never in place of them, and do not let an automation switch an appliance on a combustible gas reading.

## Getting Started

Order the circuit board with the [Gerber archive](./Gerbers/Gas_Sensor_Gerbers.zip), print the case from the [print files](./Parts) (one for the Plug-In Build, two for the Cable Build), solder the handful of components and the XIAO, and plug in the MQ module or connect it with the jumper cable. Flash the [prebuilt firmware](./Binaries) to the XIAO ESP32-C6 over USB, plug the device into a USB adapter and allow new devices to join in Zigbee2MQTT or Home Assistant. Once the indicator LED stops blinking, the device is on your network; the amber LED blinks for three minutes while the sensor warms up. Leave a new sensor powered for 48 hours before you tune the thresholds: set the amber threshold a few percent above the clean-air reading, and the red one below the reading you see with the gas the sensor is meant for.

The [Gas Sensor Zigbee Device User Manual](./Gas%20Sensor.md) has the complete bill of materials with part links, step-by-step assembly instructions with photos for both builds, the firmware flashing procedure, the threshold tuning notes and the setup of the Zigbee2MQTT converter and the Home Assistant quirk.

## Support

There are two support options:

* Free support: Use the [issues](https://github.com/ByteZoo-Automations/gas-sensor/issues) of this repository. They are answered on a best-effort basis, with no guaranteed response or resolution time (no SLA).
* Paid support: See [Support Options](https://github.com/ByteZoo-Automations/guides/blob/main/Guides/Support%20Options.md).

## Disclaimer

The Gas Sensor is a do-it-yourself design. The assembled device has not been tested or certified against any safety, radio or other regulatory standard. It is not a safety device: MQ sensors are uncalibrated hobby parts whose readings drift with temperature, humidity and age, and the device can miss a gas leak or stop working without notice. It does not replace a certified gas, smoke or carbon monoxide alarm, and it is not built for use in explosive atmospheres. Do not rely on its readings alone to protect people or property, and do not let an automation switch an appliance on a combustible gas reading. You build and use it at your own risk, and you are responsible for its safety and for its compliance with the laws that apply to you. The content of this repository is provided "as is", without warranty of any kind, under the [MIT License](./LICENSE.md). The prebuilt firmware contains third-party software under its own licenses, listed in [THIRD-PARTY-NOTICES.md](./THIRD-PARTY-NOTICES.md).

<!--- Category: Devices, Tags: Zigbee, Gas Sensor --->