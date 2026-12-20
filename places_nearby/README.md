# Places near a point

Ask your assistant for places around a point: "where can I park near the Duomo?", "a fuel station near
me", "a pharmacy near home", "a charging station near Marco". The answer has the closest candidates
with their distance, coordinates and what is known about each: fee, capacity, opening hours, whether it
is covered or underground, Telepass, the fuels sold, the sockets.

The data comes from [OpenStreetMap](https://www.openstreetmap.org/) through
[Overpass](https://wiki.openstreetmap.org/wiki/Overpass_API), with no account or key.

## What it can look for

Parking, fuel, electric charging, pharmacies, hospitals, supermarkets, restaurants, cafes, cash machines
and toilets.

## What it does not know

OpenStreetMap is written by volunteers: a place may be missing, and a field is often empty. The
blueprint tells the assistant that an empty field means "not known", not "no". The live free spaces of
a car park are never there, and prices rarely are.

For the rest the assistant can **search the web and read the page** of the two or three places it
picks, if your conversation agent has web search or page reading turned on. That is how it can tell
you the hourly price or whether a car park takes Telepass. Without them it answers with the map data
only.

## Where it searches

1. Around the place or person you name. For a town, a street or a landmark the assistant passes the
   coordinates.
2. Otherwise around where you are: the position of your
   [person](https://www.home-assistant.io/integrations/person/), asked fresh to the phone if you use the
   [companion app](https://companion.home-assistant.io/) (up to 8 seconds).
3. Without a position, around your home.

## Requirements

- An LLM-based conversation agent.
- The `overpass_query` REST command, see [rest_command.yaml](rest_command.yaml). It is the same one used by
  [Directions by road (Valhalla)](../directions_valhalla/): if you already added it, there is nothing to do.
- To be recognized, each person needs their Home Assistant user linked in **Settings → People**.

## Privacy

Overpass receives the coordinates of the point searched, which is your position when you ask "near me".
The public server is shared: the blueprint makes one request for each question. You can point the REST
command to your own Overpass server.

## Install

1. Add the `overpass_query` command, as above.
2. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Fplaces_nearby%2Fplaces_nearby.yaml)

3. Create a script from the blueprint, choose the units and save.
4. Expose the script to Assist (**Settings → Voice assistants → Expose**).
