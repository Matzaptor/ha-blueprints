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
| Avoid highways | no | yes | yes (docs) | Waze adds an option |
| Avoid unpaved roads (tracks) | no | no option seen | `use_tracks` (docs) | Waze or Google add an option |
| Avoid or force a street by name | yes, include and exclude filters | no | no | |
| Avoid limited traffic zones (ZTL) | no | no | only where OSM maps the access restriction (docs) | a backend exposes zone restrictions |
| Alternative routes | the library can; whether the action returns them is unverified | unverified | yes (docs) | check the action response |
| Leave later, arrive by | `time_delta` field, effect unverified | departure time; arrival time for transit only | no | |
| Turn by turn | no, only route name and street names | not in the action response | yes (docs) | Waze or Google return the steps |
| Incidents on the route | no | no | no | an integration exposes them, or we add TomTom or HERE traffic |
| Parking near a point | not a routing feature | Places API (key) | not a routing feature | |
| Parking that accepts Telepass | no | no | no | open data or a public API appears |

**Notes**

- Waze accepts written addresses, as the library turns them into coordinates; Google needs a Google
  Maps API key with billing. The Waze action needs one Waze entry set up in the UI, with any origin
  and destination.
- HERE has no action in Home Assistant (sensors only), so it does not fit scripts.
- Incidents: TomTom and HERE have traffic APIs with a free tier and a key. A separate traffic blueprint
  would fit better than adding them to each routing one.
- Parking near a point: OpenStreetMap through Overpass has no key. Payment methods are rarely tagged,
  and there is no reliable open data of the parking that accepts Telepass.
- ZTL: routing services mostly do not avoid them. At best a blueprint can warn when the destination
  is inside a zone we know of.

**Order.** Waze first (traffic, no key), then parking near a point, then Google (vehicle and departure
time), then Valhalla (every vehicle, directions), then traffic and incidents.
