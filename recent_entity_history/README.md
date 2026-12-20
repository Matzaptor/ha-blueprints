# Recent entity history

Ask your assistant about the recent past of any entity: "what was the living room temperature
yesterday evening?", "when was the garage door last opened?". It uses only Home Assistant's built-in
recorder, so nothing else has to be installed.

## Limits

- **Only as far back as the recorder keeps data**, 10 days by default (`purge_keep_days`). For an
  older date the assistant says the data is no longer there.
- **States only.** Attributes are not recorded by the built-in recorder.
- **Administrators only.** Home Assistant allows `recorder.get_history` only to administrators, so a
  script run by anyone else is refused, and the assistant tells them so.
- Entities excluded from the recorder have no history.

For longer history, attributes and non-administrators, use
[Entity history](../entity_history/) with the
[HA External Recorder](https://github.com/Matzaptor/ha-recorder-ext).

## What the assistant gets

- The changes of the period, oldest first, each valid from a start to an end, in your local time.
  The recorder returns at most 1000 changes per call, and the script returns 300 by default.
- A summary of what was read: first and last value; for numbers also min, max and time-weighted
  average; for other values the time spent in each state.
- A `next_start` when there is more: the assistant calls again from there only if it needs the rest.
  Each call has its own summary, because the recorder reports no total.

You say the entity by its name, and its area if several share it. If more than one matches, the
assistant gets the candidates and asks you which one you mean.

## Requirements

An LLM-based conversation agent. No configuration.

## Install

1. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Frecent_entity_history%2Frecent_entity_history.yaml)

2. Create a script from the blueprint and save.
3. Expose the script to Assist (**Settings → Voice assistants → Expose**).

## Good to know

- Any entity can be asked about: there is no list of allowed ones. Everyone who can use the assistant
  can ask about the history of every entity it can find by name.
