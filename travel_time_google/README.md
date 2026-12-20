# Travel time (Google)

Ask your assistant how long a trip takes with Google: "how long to get to Firenze Sud?", "how long to
walk to the station?", "how long by bus?", "how long if I leave at six?", "how much longer without
tolls?". The answer has the minutes, the distance, the road, the arrival time, the delay caused by
traffic and up to two alternative routes. It uses the
[Google Routes API](https://developers.google.com/maps/documentation/routes).

For the same by car with Waze, and no key, see [Travel time by road (Waze)](../travel_time_waze/). Google
adds walking, bicycle and public transport, and avoiding highways.

## What it can do

- **From where you are**, from a place you name, or from where **another person** is now.
- **Vehicle**: car, motorcycle, walking, bicycle or public transport (with the lines to take).
- **Avoid** tolls, highways or ferries, even together, for car and motorcycle.
- **Leave later**: "if I leave in two hours" asks Google for the traffic at that time (car, motorcycle
  and public transport).
- **Traffic delay**: how many minutes the traffic costs compared with an empty road.
- **Alternatives**: up to two more routes.

## Where it starts from

1. The place or person you name, if you name one.
2. Otherwise the position of your [person](https://www.home-assistant.io/integrations/person/).
3. Without GPS, the zone that person is in.
4. If that is unknown, your home.

With the [companion app](https://companion.home-assistant.io/), your phone is asked for a fresh
position before measuring, which takes up to 8 seconds.

## Requirements

- An LLM-based conversation agent.
- The `google_routes` REST command, see [rest_command.yaml](rest_command.yaml).
- A **Google Maps Platform key**, see below.
- To be recognized, each person needs their Home Assistant user linked in **Settings → People**.

## The key

1. Open the [Google Cloud Console](https://console.cloud.google.com/) and create a project, or pick one.
2. Enable **billing** on the project. Google asks for a payment method even for the free usage.
3. Open the page of the [Routes API](https://console.cloud.google.com/apis/library/routes.googleapis.com)
   and click **Enable**. The name is exactly **Routes API**, not Roads API, Routes Preferred API or
   Directions API.
4. Go to **Google Maps Platform → Keys & Credentials**, click **Create credentials → API key**, open
   **Select API restrictions**, keep only **Routes API** selected and click **Create**.
5. Paste the key in the **Google Routes API key** input of the script.

**What the key needs.** Only the **Routes API**: limit the key to it. Google recommends also one
application restriction. For a server that is **IP addresses**, which works only if your Home Assistant
always leaves from the same public address; otherwise leave the application restriction on **None** and
keep the API restriction. Do not use a website (referrer) restriction: Home Assistant calls Google from
the server, with no referrer. Google makes you financially responsible for the abuse of an unrestricted
key: set a budget alert on the project.

**Cost.** Each request has a monthly free quota, per kind, then a price for every thousand requests
(see Google's [price list](https://developers.google.com/maps/billing-and-pricing/pricing)):

| Request | Free per month |
|---|---|
| Walking, bicycle, public transport | 10,000 |
| Car with traffic | 5,000 |
| Motorcycle (two-wheeler routing) | 1,000 |

The script asks for alternative routes in every request. A question is one request, and "how much
longer without tolls" is two.

The key is stored in the script, so anyone who can read your Home Assistant configuration can read it.

## Privacy

Google receives the coordinates of the start and of the destination. When the trip starts from where you
are, that is your position.

## Install

1. Add the `google_routes` command of [rest_command.yaml](rest_command.yaml) under `rest_command:` and
   reload the REST commands.
2. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Ftravel_time_google%2Ftravel_time_google.yaml)

3. Create a script from the blueprint, paste the key, choose the language and the units, and save.
4. Expose the script to Assist (**Settings → Voice assistants → Expose**). If you also use the Waze
   script, expose only the one you prefer, or the assistant may pick either.
