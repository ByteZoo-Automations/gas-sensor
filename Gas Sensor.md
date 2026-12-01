# Gas Sensor Zigbee Device User Manual

The Gas Sensor is a Zigbee device that monitors the air with an MQ-series gas sensor. It reports the raw sensor reading and a Red / Amber / Green level to the coordinator, and shows the same level on three LEDs. The MQ-135 (air quality) is the default sensor; the MQ-3 (alcohol), MQ-4 (methane) and MQ-6 (LPG) fit the same board without changes.

> [!NOTE]
> The files that this manual refers to are in the [Parts](./Parts), [Gerbers](./Gerbers), [Guides](./Guides), [Binaries](./Binaries) and [Integrations](./Integrations) folders of this repository. To download them all, select `Code` and then `Download ZIP` on the [repository page](https://github.com/ByteZoo-Automations/gas-sensor).

> [!WARNING]
> The Gas Sensor is a do-it-yourself design. The assembled device has not been tested or certified against any safety, radio or other regulatory standard. It is not a safety device: MQ sensors are uncalibrated hobby parts whose readings drift with temperature, humidity and age, and the device can miss a gas leak or stop working without notice. It does not replace a certified gas, smoke or carbon monoxide alarm, and it is not built for use in explosive atmospheres. Do not rely on its readings alone to protect people or property, and do not let an automation switch an appliance on a combustible gas reading. Build and use it at your own risk.

The same Custom PCB can be built in two ways:

* **Plug-In Build**: The MQ Module plugs straight into a socket on the Carrier Board, and both share one enclosure.
* **Cable Build**: A right-angle header takes the place of the socket, and a 4-wire jumper cable runs to the MQ Module in its own enclosure.

## Bill of Materials

The Gas Sensor Zigbee Device consists of the following parts:

* 1x: Seeed Studio XIAO ESP32-C6 (without pin headers, it is soldered flat onto the PCB using its castellated edge pads)
  * [Seeed Studio XIAO ESP32-C6](https://www.seeedstudio.com/Seeed-Studio-XIAO-ESP32C6-p-5884.html)
  * [Seeed Studio XIAO ESP32-C6 (Amazon)](https://www.amazon.com/dp/B0DJ6N55FX)
* 1x: MQ Gas Sensor Module (MQ-135; MQ-3, MQ-4 or MQ-6 as alternatives)
  * [9 in 1 MQ Sensor Modules Kit (Amazon)](https://www.amazon.com/dp/B07D9H74LT)
* 2x: Thick Film Resistor 100kΩ 1% 1/8W (SMD, 0805)
  * [RC0805FR-07100KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07100KL/730491)
* 2x: Thick Film Resistor 150kΩ 1% 1/8W (SMD, 0805)
  * [RC0805FR-07150KL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07150KL/727614)
* 2x: Thick Film Resistor 2.7kΩ 1% 1/8W (SMD, 0805)
  * [RC0805FR-072K7L](https://www.digikey.com/en/products/detail/yageo/RC0805FR-072K7L/727706)
* 1x: Thick Film Resistor 330Ω 1% 1/8W (SMD, 0805)
  * [RC0805FR-07330RL](https://www.digikey.com/en/products/detail/yageo/RC0805FR-07330RL/730813)
* 3x: Ceramic Capacitor 100nF 50V X7R (SMD, 0805)
  * [KEMET C0805C104K5RACTU](https://www.digikey.com/en/products/detail/kemet/C0805C104K5RACTU/411169)
* 1x: LED (Red, 5mm, Diffused, Low Current)
  * [WP7113LSURDK](https://www.digikey.com/en/products/detail/kingbright/WP7113LSURDK/16602209)
* 1x: LED (Yellow/Amber, 5mm, Diffused)
  * [WP7113SYD](https://www.digikey.com/en/products/detail/kingbright/WP7113SYD/2184375)
* 1x: LED (Green, 5mm, Diffused)
  * [151051VS04000](https://www.digikey.com/en/products/detail/w%C3%BCrth-elektronik/151051VS04000/4490015)
* 1x: Female Socket (4-Pin, 0.100" (2.54mm), Right Angle) - Plug-In Build
  * [PPTC041LGBN-RC](https://www.digikey.com/en/products/detail/sullins-connector-solutions/PPTC041LGBN-RC/775898)
* 1x: Male Header (4-Pin, 0.100" (2.54mm), Right Angle) - Cable Build, in place of the Female Socket
  * [PREC004SBAN-M71RC](https://www.digikey.com/en/products/detail/sullins-connector-solutions/PREC004SBAN-M71RC/2774930)
* 1x: Jumper Cable (4-Wire, Female to Female, 0.100" (2.54mm), 6" (15cm)) - Cable Build
  * [Jumper Wire - 0.1", 4-pin, 6" (SparkFun)](https://www.sparkfun.com/products/10369)
* Plug-In Build
  * 4x: M2.2x13mm Flathead Screw (`Controller_Sensor` enclosure)
    * [Flathead Screw Set](https://www.amazon.com/dp/B0CJJLM8LX)
  * 2x: 3D Printed Parts
    * [Controller_Sensor_Base.3mf](./Parts/Controller_Sensor_Base.3mf)
    * [Controller_Sensor_Cover.3mf](./Parts/Controller_Sensor_Cover.3mf) / [Controller_Sensor_Cover_Handles.3mf](./Parts/Controller_Sensor_Cover_Handles.3mf) (wall mount version)
* Cable Build
  * 8x: M2.2x10mm Flathead Screw (4x for the `Controller` enclosure, 4x for the `Sensor` enclosure)
    * [Flathead Screw Set](https://www.amazon.com/dp/B0CJJLM8LX)
  * 4x: M2x4mm Phillips Screw (MQ Module to the `Sensor` enclosure)
    * [Phillips Screw Set](https://www.amazon.com/dp/B08ZMZ1FSR)
  * 4x: 3D Printed Parts
    * [Controller_Base.3mf](./Parts/Controller_Base.3mf)
    * [Controller_Cover.3mf](./Parts/Controller_Cover.3mf) / [Controller_Cover_Handles.3mf](./Parts/Controller_Cover_Handles.3mf) (wall mount version)
    * [Sensor_Base.3mf](./Parts/Sensor_Base.3mf)
    * [Sensor_Cover.3mf](./Parts/Sensor_Cover.3mf) / [Sensor_Cover_Handles.3mf](./Parts/Sensor_Cover_Handles.3mf) (wall mount version)
* 1x: Custom PCB
  * [Gas_Sensor_Gerbers.zip](./Gerbers/Gas_Sensor_Gerbers.zip)
* 1x: USB-C Power Adapter (5V, 1A or more) with a USB-C cable (1m or shorter)

Before assembling the device, make sure you have all the required parts, including the 3D-printed parts and the custom PCB.

> [!NOTE]
> For more information on ordering a custom PCB, see [Order Custom PCB](https://github.com/ByteZoo-Automations/guides/blob/main/Guides/Order%20Custom%20PCB.md). The board is 71 x 26 mm with four M2 mounting holes (2.2 mm), 3.5 mm in from each corner.

## Assembly Instructions

Here are the device assembly instructions:

* Carrier Board: Solder each component onto the `Custom PCB` according to the [Gas Sensor Assembly.pdf](./Guides/Gas%20Sensor%20Assembly.pdf) diagram. The PCB components are:
  * R1, R3 Thick Film Resistors (100kΩ, 0805, marked `1003`): RC0805FR-07100KL
  * R2, R4 Thick Film Resistors (150kΩ, 0805, marked `1503`): RC0805FR-07150KL
  * R5, R6 Thick Film Resistors (2.7kΩ, 0805, marked `2701`): RC0805FR-072K7L
  * R7 Thick Film Resistor (330Ω, 0805, marked `3300`): RC0805FR-07330RL
  * C1-C3 Ceramic Capacitors (100nF, 0805): C0805C104K5RACTU
  * D1 Red LED: WP7113LSURDK
  * D2 Amber LED: WP7113SYD
  * D3 Green LED: 151051VS04000
  * J1 Right-Angle Socket: PPTC041LGBN-RC (Plug-In Build) or J1 Right-Angle Header: PREC004SBAN-M71RC (Cable Build)
  * XIAO ESP32-C6

> [!NOTE]
> First, solder the ten 0805 parts (R1-R7, C1-C3) onto the top side of the `Custom PCB`. The resistors carry their value code on top; the capacitors are unmarked. Next, place the `XIAO ESP32-C6` flat on the top side with its USB-C connector over the top edge of the board and solder its 14 castellated edge pads (the PCB pads reach past the module edge and under its holes, so each joint can be soldered along the castellation or through the hole from the top). Then solder J1 and the LEDs. If the LEDs have to reach an enclosure lid, solder them on long leads.

* **Warning**: The following components require a specific orientation. Detailed instructions on how to position them on the board are provided in [Gas Sensor Board Polarity.pdf](./Guides/Gas%20Sensor%20Board%20Polarity.pdf).
  * D1-D3 LEDs (short leg in the square pad)
  * XIAO ESP32-C6 (flat on the board, USB-C over the top edge, its D0 pad at the pad marked `D0`)
  * J1 Right-Angle Socket (flat on the board, openings facing out over the left edge)
  * J1 Right-Angle Header, Cable Build (short legs in the board, long pins pointing out over the left edge)
  * MQ Module (sensor up when plugged in)

* MQ Module (Plug-In Build): Plug the module into J1 with the sensor facing up. It sticks out from the board's left edge, its circuit board about 4.5 mm above the top of the Carrier Board, with its trim pot and LM393 facing down. Never plug the module in sensor-down: that reverses its pins. The module's DO (alarm) pin is not used.

* Enclosure (Plug-In Build): Set the Carrier Board, with the MQ Module plugged in, on the four standoffs of the `Controller_Sensor` base so that the module's far end rests on the post. Lower the cover straight down over it, sensor through the round opening, LEDs in their holes and USB-C connector in its slot, and fasten it from below with the four M2.2x13mm Flathead Screw through the countersunk holes in the base.

![Figure 1.1 (Plug-In Build)](./Images/Plug-In%20Build%20-%201.jpg)

![Figure 1.2 (Plug-In Build)](./Images/Plug-In%20Build%20-%202.jpg)

* MQ Module (Cable Build): Plug the Jumper Cable onto J1 and onto the module's pins so that each wire joins the same name at both ends: AO to AO, DO to DO, GND to GND and VCC to VCC. The names are printed next to J1's pins on the Carrier Board and next to the pins on the module. The cable can be up to 1 m long with the usual AWG 26 jumper wire, and up to 2 m if the supply voltage the device reports stays at 5.0 V or above: the sensor heater's current drops the 5 V supply along the cable, and the device measures the supply on the Carrier Board, not at the module. Longer runs need thicker wire.

![Figure 2.1 (Cable Build: MQ Module)](./Images/Cable%20Build%20(MQ%20Module)%20-%201.jpg)

![Figure 2.2 (Cable Build: MQ Module)](./Images/Cable%20Build%20(MQ%20Module)%20-%202.jpg)

* Enclosure (Cable Build): Fasten the MQ Module to the four standoffs in the `Sensor` base with the four M2x4mm Phillips Screw, sensor up and pins toward the slot. Set the Carrier Board on the four standoffs of the `Controller` base. With the Jumper Cable's plugs passing through the slots, lower the `Controller` cover over its base with the LEDs in their holes and the USB-C connector in its slot, and the `Sensor` cover over its base with the sensor through the round opening. Fasten each cover from below with four M2.2x10mm Flathead Screw through the countersunk holes in the base.

> [!NOTE]
> The screws cut their own thread in the printed plastic: drive them until the head seats and no further.

![Figure 3.1 (Cable Build: Enclosure)](./Images/Cable%20Build%20(Controller)%20-%201.jpg)

![Figure 3.2 (Cable Build: Enclosure)](./Images/Cable%20Build%20(Controller)%20-%202.jpg)

![Figure 3.3 (Cable Build: Enclosure, MQ Module)](./Images/Cable%20Build%20(Controller,%20MQ%20Module)%20-%203.jpg)

* Power on the device by plugging the USB-C Power Adapter into the XIAO ESP32-C6.

> [!NOTE]
> The metal sensor can gets hot to the touch within minutes; that is the heater. A new sensor needs at least 48 hours of continuous power before its readings settle, and a few minutes of warm-up after every power-up.

## Device Software

* Flash Device Software: Flash the prebuilt firmware in the [Binaries](./Binaries) folder to the `XIAO ESP32-C6` with `esptool` (`pip install esptool`). Connect the XIAO to the computer with a USB-C data cable and run the following command from inside the folder (on Windows the port is a `COM` port):

```
python -m esptool --chip esp32c6 --port /dev/ttyACM0 --baud 460800 --before default-reset --after hard-reset write-flash @flash_args
```

> [!NOTE]
> If esptool cannot connect, hold the XIAO's `BOOT` button while plugging in the cable, then run the command again. The XIAO ESP32-C6 can be flashed before or after it is soldered to the Carrier Board.

* Zigbee2MQTT: Use the [Gas_Sensor.mjs](./Integrations/Gas_Sensor.mjs) external converter in Zigbee2MQTT. Copy the file into the `external_converters` folder next to the Zigbee2MQTT `configuration.yaml` (create the folder if it does not exist), restart Zigbee2MQTT, and then pair the device. Zigbee2MQTT 2.11.0 and later loads external converters only when `enable_external_js` is set to `true` in the `advanced` section of `configuration.yaml`; new installations have it disabled.

* Home Assistant (ZHA): Use the [Gas_Sensor.py](./Integrations/Gas_Sensor.py) quirk (quirks v2) in the Zigbee Home Automation integration. Copy the file into the custom quirks folder set with `custom_quirks_path` in the `zha` section of `configuration.yaml`, restart Home Assistant, and then pair the device. The quirk is not needed when the device is connected through Zigbee2MQTT.

> [!NOTE]
> The external converter is written for Zigbee2MQTT 2.12.1 or later and the quirk for Home Assistant 2026.7 or later. In Home Assistant the entities are named `Sensor reading`, `Level`, `Supply voltage`, `Amber threshold` and `Red threshold`, whether the device is connected through ZHA or through Zigbee2MQTT. In the Zigbee2MQTT device page the same values appear as `sensor_reading`, `level`, `supply_voltage`, `threshold_amber` and `threshold_red`.

## Device Usage

* Connect Device to Zigbee Network: After flashing the software, power on the device to start the connection process. In Zigbee2MQTT, select `Permit Join` to allow the device to connect to the Zigbee network; in Home Assistant, add a new device in the Zigbee Home Automation integration. The built-in LED blinks until the connection completes, then turns off. If you need to reconnect the device, press and hold the `BOOT` button for more than 3 seconds: the three LEDs light for a second, and the device restores the default thresholds, forgets its network and restarts.

* Warm-Up: For 3 minutes after power-up the amber LED blinks and the level reads `Warmup` while the sensor heater comes up to temperature. A new sensor also needs 48 hours of continuous power before its readings settle, so leave the device running that long before you tune the thresholds.

* Readings: The device reports a `Sensor reading` (the module output as a percentage of its supply; it rises with the gas concentration), a `Level` (`Green`, `Amber`, `Red`, `Warmup` or `Fault`) and the `Supply voltage` (the module supply, which should stay between 4.9 and 5.25 V). The green, amber and red LEDs show the level.

* Thresholds: Set the `Amber threshold` and the `Red threshold` (in percent of the module supply) from Zigbee2MQTT or Home Assistant. The level turns `Amber` at or above the amber threshold and `Red` at or above the red threshold, and drops back only 3% below each threshold so that it does not flicker. The device keeps the thresholds across power cycles and firmware updates; the defaults are 30% and 50%.

> [!NOTE]
> To tune the thresholds, watch the `Sensor reading` in clean air after the burn-in and set the amber threshold a few percent above its highest clean-air value. Then expose the sensor to the gas it is meant for (for example lighter gas for the MQ-4 and MQ-6, or alcohol vapor for the MQ-3) and pick a red threshold below the reading you see. The thresholds are specific to each sensor module and location.

* Fault: A blinking red LED and the level `Fault` mean the device sees no sensor module. Check that the module is plugged in, or its cable connected, the right way around.

* Identify: `Identify` from Zigbee2MQTT or Home Assistant chases the three LEDs for the requested time.

> [!NOTE]
> The device is a Zigbee router: it relays traffic for other devices and should stay plugged in.

<!--- Category: Devices, Tags: Zigbee, Gas Sensor --->