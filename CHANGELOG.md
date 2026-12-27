# Changelog

## 0.4.0 - Improve ZHA support and test coverage

- Add bounded ZHA write retries using the configured retry settings.
- Add a GitHub Actions workflow for automated test execution.
- Render and test the temperature conversion template for °C, °F, and K.
- Test temperature range and freshness validation paths.
- Test MQTT and ZHA write branches and source-filtered triggers.
- Document the experimental ZHA path and its hardware verification limits.

## 0.3.0 - Add experimental ZHA support

- Add a ZHA write path using the confirmed TP-WGZBA manufacturer attribute.
- Validate source-filtered triggers and temperature conversion branches with tests.
- Document the tested static behavior and the remaining hardware verification limits.
- Apply bounded ZHA write retries consistently with the Zigbee2MQTT path.

## 0.2.0 - Improve TP-WGZBA synchronization reliability

- Add bounded write retries with state confirmation.
- Resend valid values periodically to recover from missed or delayed Zigbee check-ins.
- Add validation for safety-check time-pattern values.
- Ignore generated Python test artifacts.

## 0.1.0 - Initial development release of the SONOFF TP-WGZBA (Zigbee2MQTT) remote temperature blueprint

- Select the TP-WGZBA device directly and discover its external temperature input automatically.
- Synchronize valid source changes immediately with a short configurable debounce.
- Use periodic updates as safety checks for stale or unavailable readings.
- Add configurable validation, freshness checking, and advanced entity overrides without changing the thermostat selector.
- Resend valid values periodically to improve recovery from missed or delayed Zigbee check-ins.
- Add bounded write retries with state confirmation for sleepy or delayed TP-WGZBA devices.
