# Weather by city

Ask your assistant about the weather anywhere: "what will the weather be in Tokyo tomorrow
morning?". The blueprint creates a script that returns the current conditions, a 7-day daily
forecast and the hourly forecast of one of those days.

## Requirements

An LLM-based conversation agent. No API key and no weather integration are needed.

## Install

1. Add the two entries of [rest_command.yaml](rest_command.yaml) under `rest_command:` in your
   configuration, then restart Home Assistant. A blueprint cannot do this for you.
2. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Fweather_by_city%2Fweather_by_city.yaml)

3. Create a script from the blueprint, set the language of city names and save.
4. Expose the script to Assist (**Settings → Voice assistants → Expose**).

## Settings

| Setting | Description | Default |
|---|---|---|
| Language of city names | Language code in which you say city names, for example `it` or `de` | `en` |

With `it`, both "Londra" and "London" are found. With `en`, "Londra" is a different place.

## Data and privacy

The city you ask about is sent to [Open-Meteo](https://open-meteo.com/), which provides both the
geocoding and the forecast. Nothing about your home is sent with it.

Weather data by [Open-Meteo.com](https://open-meteo.com/), licensed
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The free API is for non-commercial use
only: see the [terms](https://open-meteo.com/en/terms).
