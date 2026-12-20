# Entity history

Ask your assistant about the past of any entity: "what was the living room temperature yesterday
evening?", "when was the garage door last opened?", "how long was the light on on the 3rd?".

The script reads the history recorded by the HA External Recorder, so it goes back as far as that
database keeps data, not just the 10 days of the built-in recorder.

## What the assistant gets

- The changes of the period, oldest first, each valid from a start to an end, in your local time.
- A summary of the whole period: first and last value; for numbers also min, max and time-weighted
  average; for other values the time spent in each state. Most questions are answered from the
  summary alone.
- A `next_start` when the list is cut at the limit (300 changes by default, 1000 at most): the
  assistant calls again from there only if it needs the rest.

You say the entity by its name, and its area if several share it. If more than one matches, the
assistant gets the candidates and asks you which one you mean.

## Requirements

- An LLM-based conversation agent.
- The [HA External Recorder](https://github.com/Matzaptor/ha-recorder-ext) integration, version 2.6.0
  or later, recording the entities you want to ask about. Without it the script answers that the
  integration is missing.

## Install

1. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Fentity_history%2Fentity_history.yaml)

2. Create a script from the blueprint and save.
3. Expose the script to Assist (**Settings → Voice assistants → Expose**).

## Good to know

- Any entity can be asked about: there is no list of allowed ones. Everyone who can use the assistant
  can ask about the history of every entity it can find by name. The integration still checks the
  permissions of the person asking, if they are not an administrator.
- Long periods are slow: a year of a sensor that changes often takes about a minute. The assistant is
  told to ask for the smallest period that answers the question.
- Attributes, such as the target temperature of a thermostat, have their own blueprint:
  [Entity attribute history](../entity_attribute_history/).
- Without the HA External Recorder, use [Recent entity history](../recent_entity_history/).
