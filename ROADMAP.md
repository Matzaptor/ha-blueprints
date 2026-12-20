# Roadmap

Ideas that are waiting for something, and what we found out while designing them. Backends add
features over time: when one does, check the "Revisit when" column and build what was blocked.

## Travel by road: time, route, parking

**What we want.** Ask the assistant, from the phone and from anywhere, for the time and distance by
real road with traffic and a chosen vehicle, and for directions: avoid tolls, unpaved roads and
limited traffic zones (ZTL), alternative routes, incidents, and parking near a point, with its
payment methods (such as Telepass). Distance in a straight line already exists:
[Distance to a place](distance_to_place/).

**Design.** One blueprint per backend, with the same inputs for the assistant (origin, destination,
vehicle, when) and a description that only promises what that backend does. The origin follows the
distance blueprint: the person asking, then the position of another person ("how long until Marco is
home?"). Starting the navigation on the phone is out of scope for these blueprints.

Checked on 2026-12-20 against Home Assistant core (`services.yaml` of each integration) and the
`pywaze` library. "Docs" means from the documentation of the project, not checked in code.

| Wish | Waze Travel Time | Google Travel Time | Valhalla / OSRM (REST) | Revisit when |
|---|---|---|---|---|
| Time and distance by road | yes | yes | yes | |
| Traffic now | yes | yes | no | |
| Vehicle | car, taxi, motorcycle | driving, walking, bicycling; transit has its own action | car, bicycle, walking (docs) | |
| Avoid tolls | yes | yes | yes (docs) | |
| Avoid ferries | yes | yes | yes (docs) | |
| Avoid highways | the library can (`AVOID_PRIMARIES`), the Home Assistant action does not pass it | yes | yes (docs) | Home Assistant exposes it |
| Avoid unpaved roads (tracks) | always avoided: the library always sends `AVOID_TRAILS` | no option seen | `use_tracks` (docs) | Google adds an option |
| Avoid or force a street by name | yes, include and exclude filters | no | no | |
| Avoid limited traffic zones (ZTL) | the phone app has it; the routing API does not respect it (checked in Florence: routes to the centre enter the zone) | no | only where OSM maps the access restriction | Waze or Home Assistant expose it |
| Warn about limited traffic and low emission zones | no | no | **built**: OpenStreetMap zones (Overpass) on the route and at the destination, with hours where tagged ([Directions](directions_valhalla/)) | |
| Alternative routes | yes, up to 3 routes, each with duration, distance, name and street names | unverified | asked for, none returned in our tests | |
| Leave later, arrive by | `time_delta` is sent to Waze as `at` and changes the estimate (checked) | departure time; arrival time for transit only | no | |
| Turn by turn | no, only route name and street names | no: the action answers only duration and distance | **built** ([Directions](directions_valhalla/)), in the language you choose | Waze or Google return the steps |
| Incidents on the route | no | no | **built, optional**: roadworks, closed roads and accidents from TomTom, only if the user gives a free key ([Directions](directions_valhalla/)) | Waze or Google expose them |
| Parking near a point | not a routing feature | Places API (key) | not a routing feature | see Places below |
| Parking that accepts Telepass | not from a routing backend | not from a routing backend | not from a routing backend | the assistant's own web search and page reading can look it up; structured data would need open data or a public API |

**Notes**

- Waze takes coordinates, zones and person entities. Written addresses failed in our tests (the
  lookup raises at once, on Home Assistant 2026.12.2), so the blueprint passes coordinates. Google needs
  a Google Maps API key with billing. The Waze action needs one Waze entry set up in the UI, with any origin
  and destination.
- HERE has no action in Home Assistant (sensors only), so it does not fit scripts.
- Incidents: TomTom and HERE have traffic APIs with a free tier and a key. A separate traffic blueprint
  would fit better than adding them to each routing one.
- Parking near a point: OpenStreetMap through Overpass has no key. Payment methods are rarely tagged,
  and there is no reliable open data of the parking that accepts Telepass.
- ZTL: routing services mostly do not avoid them. At best a blueprint can warn when the destination
  is inside a zone we know of.

## Places near a point

**What we want.** "The nearest parking to X", fuel, pharmacies, and what is known about them. The
blueprint returns the candidates near a point: name, coordinates, distance and whatever
OpenStreetMap (Overpass, no key) has tagged, such as opening hours, fee, payment and capacity. The
rest, such as prices, opening hours that are not tagged, or whether Telepass is accepted, is looked
up by the conversation agent with its own web search and page reading, on those few places only. Live
free spaces are rarely on a web page: do not promise them.

**Built.** [Travel time by road (Waze)](travel_time_waze/), [Travel time (Google)](travel_time_google/),
[Directions by road (Valhalla)](directions_valhalla/) with warnings for zones, weather and optional
incidents, [Places near a point](places_nearby/) and [Show a route on the phone](route_on_phone/), which
stops at the route preview so that the person taps Start.

## Decisions

- **Limited traffic zones (ZTL): warn, do not avoid.** No backend we can reach from Home Assistant
  avoids them. Real handling stays in the navigation app (Waze has "ZTL Pass"). The directions
  blueprint warns from OpenStreetMap data; how many zones are mapped depends on the city.
- **Warn about anything that can surprise on the way**, not only about zones: tolls, ferries, roads
  closed at some hours, restricted access near the start or the destination (built); traffic delay
  from Waze, roadworks, incidents, closed roads and bad weather (to do).
- **Roadworks and incidents.** Waze's live map answers 403 to automated clients and its partner feed is
  not public; Google gives no list. TomTom traffic incidents are used **only if the user gives a free
  key**, as an optional input: the community should not have to create one. Without it that part is
  skipped. HERE is the alternative if someone wants it. The TomTom endpoint is version 5 of Traffic Incident
  Details, the recommended one; the newer Orbis version has another schema (it has no `delay` field in
  the version we tried), so moving to it means rewriting the field list.
- **Traffic delay** (built in the Waze blueprint): the estimate with live traffic against the one
  without, on the same route. **Weather** (built in Directions): Open-Meteo at the destination and along
  the route, at the time of passing.
- **Starting the navigation, later.** When we build it, it stops one step before the guidance: the
  phone opens the app with the route shown and the person taps "Start". No automatic start. It
  replaces the user-specific scripts of the first users with a blueprint: person from the user who
  asks, phone from the person, places by name.
- **Public services.** Valhalla and Overpass are shared public servers: the blueprints use them with
  moderation and say so. The main Overpass server asks automated clients to run their own; the
  default is the OpenStreetMap France mirror, and the URLs can be changed.
