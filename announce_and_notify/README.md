# Announce and notify

Ask your assistant to tell people something for you: "announce that I'm coming home", "tell everyone
I'm on my way", "let Marco know I'm going to refuel and I'll join him later", "announce in the living
room that dinner is ready".

The assistant writes the sentence and chooses where it goes, so it fits what you said and who it is
for. The sentence is spoken on speakers, sent as a notification to phones, or both.

## How it works

- **The assistant writes the message** in your language, about you, using your name from Home
  Assistant: "Matteo is on the way home". When it is for one person it names them.
- **You say who and where** in the request. "Announce" and "say" mean speakers: a name, a room, or the
  whole house. "Notify", "let know" and "warn" mean notifications: a person's name, or everybody.
  Nothing is sent to a target you did not name.
- **"Everybody" never includes you**, so you do not notify your own phone.
- **One phone per person.** A person is notified on the first companion app device linked to them in
  **Settings → People**, so a phone and a watch do not both buzz. Name the watch, or any device, to
  notify that one.
- **Speakers that are Assist satellites** announce with `assist_satellite.announce`: a short chime and
  then the sentence, never over it. Any other speaker that can play
  media speaks through `tts.speak`, which does not restore what was playing.

## Allow and block lists

Two settings in the blueprint decide what the assistant may use, for speakers and for phones
separately: all of them, only the ones you list, or all except the ones you list. The assistant is
never told about a speaker or a phone that is blocked.

## Requirements

- An LLM-based conversation agent.
- For notifications, the [companion app](https://companion.home-assistant.io/) on each phone, and each
  person linked to their phone in **Settings → People**.
- For speakers, Assist satellites or any `media_player` that can play media. For the ones that are not
  satellites, choose a text-to-speech entity in the blueprint.
- To know who is asking, each person needs their Home Assistant user linked in **Settings → People**.
  Otherwise the sentence uses the name you set for "nobody is recognized".

## Install

1. Import the blueprint:

   [![Import the blueprint into your Home Assistant.](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2FMatzaptor%2Fha-blueprints%2Fblob%2Fmain%2Fannounce_and_notify%2Fannounce_and_notify.yaml)

2. Create a script from the blueprint, set the text-to-speech and the allow or block lists, and save.
3. Expose the script to Assist (**Settings → Voice assistants → Expose**).

## Good to know

- Everyone who can talk to the assistant can make it announce and notify. Use the block lists to
  keep it away from speakers and phones where that is not welcome, such as a bedroom.
- Notifications use the companion app only. Other channels, such as Telegram, are not supported.
- The answer tells the assistant what was announced and who was notified, and which names were not
  found, so it can tell you.
