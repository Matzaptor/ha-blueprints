# Travel time by road (Waze)

Ask your assistant how long a trip takes by real road, with current traffic: "how long to get to
Firenze Sud?", "how long until Marco is home?", "how long if I leave in two hours?", "how much longer
without tolls?". The answer has the minutes, the distance, the roads taken, the time of arrival and up
to two alternative routes.

For the plain straight-line distance use [Distance to a place](../distance_to_place/).

## What it can do

- **From where you are**, from a place you name, or from where **another person** is now.
- **Vehicle**: car, taxi or motorcycle.
- **Avoid tolls or ferries**, when you ask. For "how much longer without tolls" the assistant asks twice
  and compares.
- **Leave later**: "if I leave in two hours" asks Waze for the traffic at that time.
- **Alternatives**: up to two more routes, with their minutes and roads.
- **Traffic delay**: how many minutes the traffic costs compared with an empty road, when it is slow or heavy.

## Where it starts from

1. The place or person you name, if you name one.
2. Otherwise the position of your [person](https://www.home-assistant.io/integrations/person/).
3. Without GPS, the zone that person is in.
4. If that is unknown, your home.

With the [companion app](https://companion.home-assistant.io/), your phone is asked for a fresh
position before measuring, which takes up to 8 seconds.

## Requirements

- An LLM-based conversation agent.
- The [Waze Travel Time](https://www.home-assistant.io/integrations/waze_travel_time/) integration set
  up once: **Settings → Devices & services → Add integration**. It asks for an origin, a destination
  and a region; any two places will do, they are not used by this blueprint. Waze needs no account or
  key.
- To be recognized, each person needs their Home Assistant user linked in **Settings → People**.

Setting up the integration creates a sensor that asks Waze for the trip every few minutes. This
blueprint does not need it: you can disable the sensor (**Settings → Devices & services → Waze Travel
Time → the sensor → Settings → Enabled**). The action it uses keeps working.

## Install

1. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Ftravel_time_waze%2Ftravel_time_waze.yaml)

2. Create a script from the blueprint, choose your Waze region and the units, and save.
3. Expose the script to Assist (**Settings → Voice assistants → Expose**).

## Good to know

- Your own places are your [zones](https://www.home-assistant.io/integrations/zone/), by name. People
  are found by name too. Zones and people are shared: everyone who uses the assistant can ask about
  them all.
- **Written addresses do not work**: the Waze lookup of an address failed in our tests, so the
  assistant passes coordinates. Those of towns and addresses come from the language model, so they
  are approximate: good for a town, less for a house number.
- Waze is not an official service of the integration: it can change without notice.
- It cannot avoid limited traffic zones (ZTL) or highways, and it always avoids unpaved roads. What
  each routing service can do, and what we are waiting for, is in the [roadmap](../ROADMAP.md).
