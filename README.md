# ha-blueprints

[![Validate](https://github.com/Matzaptor/ha-blueprints/actions/workflows/validate.yml/badge.svg)](https://github.com/Matzaptor/ha-blueprints/actions/workflows/validate.yml)
[![License](https://img.shields.io/github/license/Matzaptor/ha-blueprints)](LICENSE)

Home Assistant blueprints that give an LLM conversation agent new abilities through Assist.

## Blueprints

| Blueprint | What it does | Install |
|---|---|---|
| [Weather by city](weather_by_city/) | Current weather and forecast for any city in the world | [Instructions](weather_by_city/README.md#install) |
| [Distance to a place](distance_to_place/) | How far a place is from you, or between two places | [Instructions](distance_to_place/README.md#install) |
| [List batteries](list_batteries/) | Which devices are running out of battery | [Instructions](list_batteries/README.md#install) |
| [Entity history](entity_history/) | States of any entity in the past, with a summary of the period. Needs [HA External Recorder](https://github.com/Matzaptor/ha-recorder-ext) | [Instructions](entity_history/README.md#install) |
| [Entity attribute history](entity_attribute_history/) | Past values of an attribute, such as a thermostat's current temperature. Needs HA External Recorder | [Instructions](entity_attribute_history/README.md#install) |
| [Recent entity history](recent_entity_history/) | The same for the last days, with the built-in recorder. Administrators only | [Instructions](recent_entity_history/README.md#install) |
| [Announce and notify](announce_and_notify/) | Tell people something for you, out loud on speakers and as a phone notification, with the sentence and the targets chosen by the assistant | [Instructions](announce_and_notify/README.md#install) |
| [Travel time by road (Waze)](travel_time_waze/) | How long a trip takes by road with traffic, by car, taxi or motorcycle, avoiding tolls, leaving later, with alternatives. Needs the Waze Travel Time integration | [Instructions](travel_time_waze/README.md#install) |
| [Travel time (Google)](travel_time_google/) | How long a trip takes with Google: car with traffic, motorcycle, walking, bicycle or public transport, leaving later, avoiding tolls or highways, with alternatives. Needs a Google Maps Platform key | [Instructions](travel_time_google/README.md#install) |
| [Directions by road (Valhalla)](directions_valhalla/) | Directions by road: main roads, turns and warnings for tolls, ferries and limited traffic zones (ZTL), by car, motorcycle, bicycle or on foot. Needs two REST commands | [Instructions](directions_valhalla/README.md#install) |
| [Places near a point](places_nearby/) | Parking, fuel, charging, pharmacies and more near a point, with fee, hours, capacity and Telepass where OpenStreetMap knows them. Needs the `overpass_query` REST command | [Instructions](places_nearby/README.md#install) |
| [Show a route on the phone](route_on_phone/) | Opens the route on the phone of whoever asks, in Google Maps, Apple Maps or Waze, and they tap Start. Never starts the guidance by itself | [Instructions](route_on_phone/README.md#install) |
| [Play on Spotify](spotify_play/) | A song, an album, a playlist or the usual one, on the asker's own Spotify, phone or speaker. Needs the Spotify integration and Music Assistant for the search | [Instructions](spotify_play/README.md#install) |
| [Queue songs on Spotify](spotify_queue/) | Adds songs to the asker's queue in the background, such as a playlist the assistant composes. Same needs as Play | [Instructions](spotify_queue/README.md#install) |
| [Control Spotify](spotify_control/) | Next, previous, pause, shuffle, repeat, volume and what is playing | [Instructions](spotify_control/README.md#install) |

## Keys and permissions

Only the Google travel time blueprint needs a key; one more is optional in the directions blueprint. Nothing else needs an account.

| Blueprint | External service | Key or permission needed |
|---|---|---|
| Weather by city, Distance to a place, List batteries | Open-Meteo (weather only) | None |
| Entity history, Entity attribute history | HA External Recorder | None for the users. The integration must be installed |
| Recent entity history | Home Assistant's recorder | Administrators only |
| Announce and notify | None | The speakers and phones you allow |
| Travel time by road (Waze) | Waze, through the Waze Travel Time integration | None. The integration must be set up once |
| Travel time (Google) | Google Routes API | A Google Maps Platform key, from a project with billing, limited to the **Routes API**. See [the instructions](travel_time_google/README.md#the-key) |
| Directions by road (Valhalla) | Valhalla, Overpass and Open-Meteo | None |
| Directions by road (Valhalla), optional | TomTom Traffic Incident Details, version 5 | A free TomTom key limited to the **Traffic API** only. Not restricted to a website. See [the instructions](directions_valhalla/README.md#roadworks-and-incidents-optional) |
| Places near a point | Overpass | None |
| Show a route on the phone | None | The companion app on the phone |
| Play, Queue and Control Spotify | Spotify, and Music Assistant for the search | A Spotify Premium account linked to each integration. On Android the companion app |

A key is stored in the script that uses it, so anyone who can read your Home Assistant configuration can
read it. The blueprints never contain a key.

## Requirements

- Home Assistant. Tested on 2026.12. Each blueprint states its minimum version when it is known.
- An LLM-based conversation agent (Claude, ChatGPT, Gemini...). The built-in Assist agent does not
  use these scripts.

Some blueprints need a few lines of YAML configuration: each folder says which.

## Roadmap

Ideas waiting for a backend to support them are in [ROADMAP.md](ROADMAP.md).

## Contributing

Bug reports and ideas are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). Report vulnerabilities
privately, as described in [SECURITY.md](SECURITY.md).

## License

[Apache 2.0](LICENSE).
