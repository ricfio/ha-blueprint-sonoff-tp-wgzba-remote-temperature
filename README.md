# SONOFF TP-WGZBA (Zigbee2MQTT) - Remote Temperature

[![Import blueprint in Home Assistant](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fricfio%2Fha-blueprint-sonoff-tp-wgzba-remote-temperature%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fsonoff-tp-wgzba-remote-temperature.yaml)

Home Assistant blueprint for synchronizing an external temperature sensor with a SONOFF TP-WGZBA thermostat.

## Features

- Converts °C, °F and K readings to °C.
- Rejects non-numeric, unavailable, out-of-range and stale readings.
- Writes valid readings with `number.set_value`.
- Never changes the thermostat's temperature-source selector.
- Supports startup, immediate source changes, and periodic safety checks.
- Resends the current valid value periodically to recover from missed or delayed Zigbee check-ins.
- Retries writes a limited number of times when the TP-WGZBA does not report the requested value back.
- Debounces rapid source updates.
- Leaves the last external value unchanged when the source is not reliable.

## Requirements

- Home Assistant 2024.10 or later.
- A TP-WGZBA exposing `external_temperature_input`, or a ZHA quirk supporting the TP-WGZBA manufacturer cluster.
- Zigbee2MQTT is supported through its number entity. ZHA uses the number entity when available, otherwise the confirmed manufacturer-specific write path.

## Installation

Import `blueprints/automation/sonoff-tp-wgzba-remote-temperature.yaml` in **Settings → Automations & scenes → Blueprints → Import blueprint**, or copy it into `<config>/blueprints/automation/`.

Select the TP-WGZBA device and the remote sensor. Before enabling the automation, manually set the thermostat selector to `remote_temperature` if desired. The blueprint discovers the external temperature input entity and never changes the thermostat selector. An optional number-entity override is available in Advanced.

The Advanced synchronization options control how many times a write is retried and how long the automation waits between retries. Retries are bounded and stop as soon as the target number reports the requested value.

## Offline handling

If the source is invalid or stale, the blueprint leaves the last external value and the thermostat selector unchanged. The user can manually select `local_temperature` or `remote_source_offline` when required.

The blueprint validates the sensor state, unit, configured temperature range and `last_reported` age. The firmware response to an offline remote source should still be verified on the actual thermostat.

The accepted temperature range is `0…99.9 °C`, matching the documented range of the TP-WGZBA `external_temperature_input`. Values outside this hardware range are rejected and the last external value is left unchanged. The periodic safety check resends a valid value even when the source state has not changed, which can help when a battery-powered or sleepy Zigbee device misses a command or applies it only at a later check-in.

For ZHA installations without a number entity, the blueprint writes endpoint 1, cluster `0xFC11`, attribute `0x7009`, using an integer value equal to Celsius multiplied by 100. The bounded retry settings also apply to this path. This path is based on the [TP-WGZBA quirk pull request in `zha-device-handlers`](https://github.com/zigpy/zha-device-handlers/pull/5201) and has not been verified on physical ZHA hardware.

## Known limitations

No physical TP-WGZBA or ZHA test environment is included in this repository. Hardware verification remains necessary for firmware fallback behavior, entity availability after Zigbee restarts, ZHA entity exposure, and the manufacturer-specific write path. Home Assistant and Zigbee2MQTT cannot force a battery-powered source sensor to report more often than its firmware and reporting configuration allow.

## References

- [SONOFF TP-WGZBA product page](https://sonoff.tech/products/sonoff-thermostat-core-zigbee-smart-thermostat-tp-wgzba)
- [SONOFF Home Assistant instructions](https://sonoff.tech/en-it/blogs/news/home-assistant-blueprint-for-sonoff-thermostats-with-external-temperature-sensor)

## License

MIT. This project is not affiliated with or endorsed by SONOFF or ITEAD.
