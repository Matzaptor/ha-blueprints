# Distance to a place

Ask your assistant how far something is: "how far is the Firenze Sud exit?" or "how far is Rome from
Florence?". The distance is in a straight line, not by road.

## Where it measures from

1. The starting point you name, if you name one.
2. Otherwise the position of your [person](https://www.home-assistant.io/integrations/person/).
3. Without GPS, the zone that person is in.
4. If that is unknown, or Home Assistant does not know who is asking, your home.

With the [companion app](https://companion.home-assistant.io/), your phone is asked for a fresh
position before measuring, which takes up to 8 seconds.

## Requirements

- An LLM-based conversation agent. No external service and no configuration.
- To be recognized, each person needs their Home Assistant user linked in **Settings → People**.

## Install

1. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Fdistance_to_place%2Fdistance_to_place.yaml)

2. Create a script from the blueprint and save.
3. Expose the script to Assist (**Settings → Voice assistants → Expose**).

## Good to know

- Your own places are your [zones](https://www.home-assistant.io/integrations/zone/), by name.
  Zones are shared: everyone who uses the assistant can ask about all of them.
- Coordinates of towns and addresses come from the language model, so they are approximate.
