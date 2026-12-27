from pathlib import Path

import yaml


BLUEPRINT = Path(__file__).parents[1] / "blueprints/automation/sonoff-tp-wgzba-remote-temperature.yaml"


class BlueprintLoader(yaml.SafeLoader):
    pass


BlueprintLoader.add_constructor(
    "!input", lambda loader, node: loader.construct_scalar(node)
)


def load_blueprint():
    with BLUEPRINT.open(encoding="utf-8") as file:
        return yaml.load(file, Loader=BlueprintLoader)


def test_blueprint_metadata_and_inputs():
    blueprint = load_blueprint()["blueprint"]
    assert blueprint["name"] == "SONOFF TP-WGZBA (Zigbee2MQTT) - Remote Temperature"
    assert blueprint["author"] == "Riccardo Fiorenza"
    assert "source_url" not in blueprint
    assert "target_device" in blueprint["input"]["thermostat"]["input"]
    assert "source_entity" in blueprint["input"]["thermostat"]["input"]


def test_blueprint_keeps_source_selection_manual():
    text = BLUEPRINT.read_text(encoding="utf-8")
    assert "select.select_option" not in text
    assert "number.set_value" in text


def test_blueprint_declares_all_inputs_used():
    text = BLUEPRINT.read_text(encoding="utf-8")
    for input_name in (
        "target_device",
        "source_entity",
        "debounce_seconds",
        "safety_pattern",
        "write_retries",
        "retry_delay_seconds",
        "stale_minutes",
        "minimum_celsius",
        "maximum_celsius",
        "number_override",
    ):
        assert f"!input {input_name}" in text


def test_safety_interval_options_use_valid_time_pattern_values():
    blueprint = load_blueprint()["blueprint"]
    options = blueprint["input"]["timing"]["input"]["safety_pattern"]["selector"]["select"]["options"]
    values = {option["value"] for option in options}
    assert values == {"/10", "/15", "/30", "0"}
    assert all(value == "0" or value.startswith("/") for value in values)
    assert all(value == "0" or 1 <= int(value[1:]) <= 59 for value in values)
