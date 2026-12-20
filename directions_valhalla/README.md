# Directions by road (Valhalla)

Ask your assistant how to get somewhere: "how do I get to Florence?", "which roads to Naples without
tolls?", "how do I walk to the station?". The answer has the main roads in order with the kilometers on
each, the turns step by step (in your language) and a list of **warnings** about what to expect on the
way.

For how long a trip takes with live traffic use [Travel time by road (Waze)](../travel_time_waze/).

## What it can do

- **Directions** by car, motorcycle, bicycle or on foot, from where you are, from a place you name or
  from where another person is now.
- **Main roads** in order ("A13 for 105 km, then A1"), so the assistant can answer in one sentence
  while you drive. The turn-by-turn steps are read a few at a time on request.
- **Avoid** tolls, highways, ferries or unpaved roads, when you ask.
- **Warnings** for the route:
  - toll roads, ferries and roads closed at some hours (from Valhalla);
  - **limited traffic zones (ZTL)** and **low emission zones** that the route enters or that contain the
    destination, with their hours when OpenStreetMap has them.

The zones come from [OpenStreetMap](https://wiki.openstreetmap.org/wiki/Tag:boundary%3Dlimited_traffic_zone):
how many are mapped depends on the city, so no warning does not prove there is no ZTL. The blueprint
only warns, it does not route around the zones: with a permit, or when the zone is open, you may enter.

- **Weather** at the destination and along the route, at the time you would pass: storms, snow, ice,
  freezing rain, heavy rain, fog and strong wind, from [Open-Meteo](https://open-meteo.com/) with no
  account. Turn it off with **Check the weather on the way**.
- **Roadworks, closed roads and accidents** near the route, with where, the delay and until when, if you
  give a free [TomTom](https://my.tomtom.com/) key (see below). Without a key this part is skipped.

## Not included

- **Traffic.** The minutes are those of an empty road. Use the Waze blueprint for traffic.

## Requirements

- An LLM-based conversation agent.
- REST commands in your `configuration.yaml`, see [rest_command.yaml](rest_command.yaml). They use
  two free public services, with no account or key:
  - [Valhalla](https://valhalla.github.io/valhalla/) of the OpenStreetMap community, for the route;
  - an [Overpass](https://wiki.openstreetmap.org/wiki/Overpass_API) mirror, for the zones.
- To be recognized, each person needs their Home Assistant user linked in **Settings → People**.

## Roadworks and incidents (optional)

Valhalla and OpenStreetMap know nothing about roadworks or accidents. If you want them, create a free
key and paste it in the **TomTom key** input of the script:

1. Sign up at [my.tomtom.com](https://my.tomtom.com/) (no credit card).
2. Open [API & SDK Keys](https://my.tomtom.com/keys) and limit the key to the **Traffic API**. **Saving
   the restriction gives the key a new value**, so copy it only after you save, and copy it again if you
   change the restrictions later. A key called **My first API key**
   is already created for you. TomTom's guide is
   [How to get a TomTom API key](https://docs.tomtom.com/platform/documentation/my-tomtom/how-to-get-a-tomtom-api-key).
3. Paste it in the **TomTom key** input of the script.
4. Add the `tomtom_incidents` command of [rest_command.yaml](rest_command.yaml) too.

**What the key needs.** The service used is **Traffic Incident Details** (version 5), part of the
**Traffic API**. In the key settings you can limit the key to the services it may use: choosing **Traffic
API** only is enough and is the safest choice (tested: it works). If you use a company account, pick a
project that includes the Traffic API. Do not restrict the key to a website (referrer): Home Assistant
calls TomTom from the server, with no referrer. A restriction by IP address works only if your Home
Assistant always leaves from the same public address. If TomTom answers 403, the key is not allowed for
this service, and the script says that incidents could not be checked. The same happens, with a 401, when the key you
   pasted is not the current one, for example because you changed its restrictions afterwards.

TomTom also has a newer version of this service, based on Orbis Maps, with other field names. This
blueprint uses version 5, the one TomTom recommends in place of the deprecated version 4.

The weather and the incidents ask only for the areas the route crosses, never for your name.

The free plan has about 2,500 requests a day shared across TomTom's APIs. A question uses one request
for every 80 km of route or so, at most six. Only the incidents within a few hundred meters of the route
are listed, the closures first.

The key is stored in the script, so anyone who can read your Home Assistant configuration can read it.

## Privacy

Valhalla receives the coordinates of the start and of the destination, and Overpass those of the route
and of the destination. If you use the TomTom key, TomTom receives the areas the route crosses. When the trip starts from where you are, that is your position. If you do not
want that, run your own Valhalla and Overpass and change the two URLs in `rest_command.yaml`. The public
servers are shared: use them with moderation. If Overpass is busy, the directions still come, with a
note that the zones could not be checked. To skip the zone check, turn off **Check limited traffic
zones** in the script.

## Install

1. Add the commands of [rest_command.yaml](rest_command.yaml) under `rest_command:` and reload them.
   `tomtom_incidents` is needed only if you use the key, `openmeteo_route_weather` only if you check the weather.
2. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Fdirections_valhalla%2Fdirections_valhalla.yaml)

3. Create a script from the blueprint, choose the language of the directions (`it-IT`, `en-US`...) and
   the units, and save.
4. Expose the script to Assist (**Settings → Voice assistants → Expose**).
