# Project Context

## Blueprint

SONOFF TP-WGZBA (Zigbee2MQTT) - Remote Temperature

## Purpose

Synchronize a validated external temperature sensor with the TP-WGZBA
`external_temperature_input` entity.

## Integration scope

Zigbee2MQTT is the primary supported integration. The blueprint selects the
TP-WGZBA device, discovers its external temperature input, and provides an
advanced number-entity override for installations with non-standard entity
names.

## Important behavior

- The blueprint updates only `external_temperature_input`.
- It never changes the thermostat temperature-source selector.
- The user must manually select `remote_temperature` when desired.
- Valid source changes are synchronized after a configurable debounce.
- Periodic triggers are safety checks for stale or unavailable readings.
- Invalid readings leave the last external value unchanged.
- Accepted values use °C, °F, or K and must convert to the TP-WGZBA range of
  `0...99.9 °C`.

## Release state

The current initial release is `0.1.0`. Keep the version synchronized between
the blueprint comment and `CHANGELOG.md`; do not duplicate it in the README.

## Verification limits

Static YAML validation is available locally. Physical TP-WGZBA behavior,
Zigbee2MQTT delivery, and ZHA compatibility require testing in a real Home
Assistant installation.
