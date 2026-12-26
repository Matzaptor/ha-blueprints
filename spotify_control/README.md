# Control Spotify

"Next song", "pause", "louder", "volume at 30", "repeat this one", "what is playing?": your assistant
controls **your** Spotify.

## What it can do

- Next, previous, pause and resume; with Spotify idle it presses the buttons on your Android phone.
- Shuffle and repeat (song, all, off).
- Volume: of the phone when the music is there, otherwise of the Spotify device. Up, down or a level in
  percent.
- What is playing, on which device.

Set **Volume steps of the phones** if the media volume of your phone does not have 15 steps.

## Who is who

One script serves the whole home. In **Spotify accounts** add one entry for each person:

| Field | What to put |
|---|---|
| Person | The person, linked to their Home Assistant user in **Settings → People** |
| Spotify media player | The player of **their** Spotify account. Each account is one Spotify integration entry |
| Name of their phone in Spotify | The Connect device name, as in the player's `source_list` attribute, for example `Pixel of Alex` |
| Their phone | Only if it is not the first phone of the person. Watches and iPhones are skipped when it is picked automatically |
| Their usual playlist | A link or a `spotify:playlist:...` URI (used by Play) |

The script uses the account of **whoever asks**. A request from an unknown user, such as a voice
satellite, uses the **shared player and speaker** if you set them, and never touches a phone; without
them it is refused, and the assistant can fall back to its normal media player tools.

Use the same accounts in the three Spotify blueprints.

## Requirements

- Home Assistant 2025.7 or later.
- An LLM-based conversation agent.
- The Spotify integration for each account.
- For the phone buttons and volume, the companion app on Android.

## Good to know

- Playing needs **Spotify Premium** (a limit of the Spotify API).
- Waking Spotify and setting the phone volume work on **Android** only. It needs the companion app with
  the permission to display over other apps, and the **music volume sensor** enabled for the volume.
  On an iPhone, Spotify has to be open already.
- Home Assistant refreshes the list of Spotify Connect devices **every 5 minutes**: a device that has
  just appeared may not be found yet.
- Some playlists made by Spotify cannot be started through the API on every account.

## Install

1. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Fspotify_control%2Fspotify_control.yaml)

2. Create a script from the blueprint, add the accounts and save.
3. Expose the script to Assist (**Settings → Voice assistants → Expose**).
