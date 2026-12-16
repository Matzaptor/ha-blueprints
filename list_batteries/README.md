# List batteries

Ask your assistant "which devices need new batteries?". The script returns every battery sensor with
its percentage, lowest first. Phones, watches and other companion app devices are left out.

## Requirements

An LLM-based conversation agent. No configuration.

## Install

1. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Flist_batteries%2Flist_batteries.yaml)

2. Create a script from the blueprint and save.
3. Expose the script to Assist (**Settings → Voice assistants → Expose**).
