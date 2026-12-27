from pathlib import Path

import yaml
from jinja2 import Template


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


def test_triggers_are_source_filtered_and_time_pattern_is_valid():
    automation = load_blueprint()
    triggers = automation["triggers"]
    source_triggers = [trigger for trigger in triggers if trigger.get("id") == "source_changed"]
    assert len(source_triggers) == 1
    assert source_triggers[0]["trigger"] == "event"
    assert source_triggers[0]["event_type"] == "state_changed"
    assert source_triggers[0]["event_data"] == {"entity_id": "source_entity"}

    time_trigger = next(trigger for trigger in triggers if trigger.get("id") == "safety_check")
    assert time_trigger == {
        "trigger": "time_pattern",
        "minutes": "safety_pattern",
        "id": "safety_check",
    }
    assert not any(
        trigger.get("trigger") == "event"
        and trigger.get("event_type") == "state_changed"
        and "event_data" not in trigger
        for trigger in triggers
    )


def test_temperature_conversion_and_mqtt_zha_branches_are_present():
    text = BLUEPRINT.read_text(encoding="utf-8")
    assert "(value | float - 32) * 5 / 9" in text
    assert "value | float - 273.15" in text
    assert "minimum_celsius | float <= celsius | float <= maximum_celsius | float" in text
    assert "stale_minutes | int(0) == 0 or age | float <= stale_minutes | int(0)" in text
    assert "number.set_value" in text
    assert "zha.set_zigbee_cluster_attribute" in text
    assert "cluster_id: 0xFC11" in text
    assert "attribute: 0x7009" in text
    assert "celsius | float * 100" in text
    assert text.count("zha.set_zigbee_cluster_attribute") == 2


def test_temperature_conversion_template_renders_supported_units():
    blueprint = load_blueprint()
    conversion_template = blueprint["actions"][1]["variables"]["celsius"]

    def is_number(value):
        try:
            float(value)
            return True
        except (TypeError, ValueError):
            return False

    def render(value, unit):
        return float(
            Template(conversion_template).render(
                value=value,
                unit=unit,
                is_number=is_number,
            ).strip()
        )

    assert render(21.5, "°C") == 21.5
    assert render(68, "°F") == 20.0
    assert render(293.15, "K") == 20.0


def test_validation_template_checks_range_and_freshness():
    blueprint = load_blueprint()
    validation_template = blueprint["actions"][1]["variables"]["valid"]

    def render(celsius, age, stale_minutes=120, minimum=0, maximum=99.9):
        return Template(validation_template).render(
            celsius=celsius,
            age=age,
            stale_minutes=stale_minutes,
            minimum_celsius=minimum,
            maximum_celsius=maximum,
        ).strip().lower() == "true"

    assert render("20", 10)
    assert not render("-1", 10)
    assert not render("100", 10)
    assert not render("20", 121)
    assert render("20", 121, stale_minutes=0)
    assert not render("", 10)


def test_mqtt_and_zha_write_actions_have_expected_targets():
    actions = load_blueprint()["actions"]
    serialized = repr(actions)
    assert "number.set_value" in serialized
    assert "zha.set_zigbee_cluster_attribute" in serialized

    def find_zha_actions(value):
        found = []
        if isinstance(value, list):
            for item in value:
                found.extend(find_zha_actions(item))
        elif isinstance(value, dict):
            if value.get("action") == "zha.set_zigbee_cluster_attribute":
                found.append(value)
            for item in value.values():
                found.extend(find_zha_actions(item))
        return found

    zha_actions = find_zha_actions(actions)
    assert len(zha_actions) == 2
    for action in zha_actions:
        assert action["data"]["endpoint_id"] == 1
        assert action["data"]["cluster_id"] == 0xFC11
        assert action["data"]["attribute"] == 0x7009
        assert action["data"]["cluster_type"] == "in"
