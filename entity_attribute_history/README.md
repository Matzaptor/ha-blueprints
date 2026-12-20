# Entity attribute history

Ask your assistant about the past of an attribute: "how hot did the bedroom thermostat get
yesterday?", "what was the outside temperature on the 3rd?". An attribute is a value listed with an
entity besides its state, such as the `current_temperature` of a thermostat or the `brightness` of a
light.

It works like [Entity history](../entity_history/): the same fields, the same summary, the same
paging, and each change holds the `value` of the attribute instead of the state. If the attribute
does not exist, or was never recorded, the answer lists the attributes the entity has.

## Requirements

- An LLM-based conversation agent.
- The [HA External Recorder](https://github.com/Matzaptor/ha-recorder-ext) integration, version 2.6.0
  or later, recording the entities you want to ask about. Without it the script answers that the
  integration is missing.

Only the HA External Recorder can answer this: Home Assistant's built-in recorder does not keep the
history of attributes.

## Install

1. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Fentity_attribute_history%2Fentity_attribute_history.yaml)

2. Create a script from the blueprint and save.
3. Expose the script to Assist (**Settings → Voice assistants → Expose**).

## Good to know

- For the state of an entity (on, off, a sensor reading) use [Entity history](../entity_history/).
  The script refuses a request for "state" as an attribute and says so.
- Any entity can be asked about: there is no list of allowed ones. Everyone who can use the assistant
  can ask about the history of every entity it can find by name.
