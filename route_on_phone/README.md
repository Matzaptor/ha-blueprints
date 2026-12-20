# Show a route on the phone

Ask your assistant "take me to the station", "navigate to home", "show me the way to Marco": the map
app opens on **your phone** with the route already drawn, and you tap **Start**. The blueprint never
starts the guidance by itself, so you can look at the route, change it or choose another before you go.

For the minutes and the kilometers use [Travel time (Google)](../travel_time_google/) or
[Travel time by road (Waze)](../travel_time_waze/); for the roads to take and the warnings use
[Directions by road (Valhalla)](../directions_valhalla/).

## What it can do

- Opens the route on the phone of **the person who asks**, or on the one you name. Nobody is
  hard-coded.
- **Google Maps, Apple Maps or Waze**, your choice. Waze does only driving: for walking, bicycle or
  transit the script uses Google Maps.
- **Where to go**: one of your [zones](https://www.home-assistant.io/integrations/zone/) by name (home,
  work, your parents' house), the place where a **person** is now, an address as you say it, or
  coordinates.
- **Vehicle**: car, walking, bicycle or public transport. Avoid tolls or highways, with Google Maps by
  car.
- **On Android** a notification you tap, or the app opened directly (see below). **On iPhone** a
  notification you tap.

## Which phone

1. **The one you name.** "Take Marco to the station" or "open it on the iPhone": pass the name of a person
   (their first phone), or a brand or model such as Samsung or iPhone.
2. **Otherwise the phone of the person who asks**, found from their Home Assistant user. A watch is
   used only when a person has no phone.
3. **If it cannot be told**, the script answers with the list of the phones, and the assistant asks which
   one you mean.

## Opening the app directly on Android

By default the script sends a notification and you tap it, which works everywhere. If you choose **Open
the app directly**, the script asks the phone to open the map app at once. For that Android needs, for
the Home Assistant app, the permission to **display over other apps**, and the phone may refuse while
it is locked. See the
[companion app documentation](https://companion.home-assistant.io/docs/notifications/notification-commands/#launch-an-android-app-or-intent).
iPhones cannot open an app from a notification command: they always get the notification.

## Requirements

- An LLM-based conversation agent.
- The companion app on the phone, and the person linked to the Home Assistant user in
  **Settings → People**.
- No account and no key.

## Install

1. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Froute_on_phone%2Froute_on_phone.yaml)

2. Create a script from the blueprint, choose the map app, what to do on Android and the text of the
   notification, and save.
3. Expose the script to Assist (**Settings → Voice assistants → Expose**).
