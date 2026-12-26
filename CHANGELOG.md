# Changelog

All notable changes are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

## [1.5.1] - 2026-12-26

### Fixed

- Play on Spotify: it could answer that all was well when Spotify had not started the requested music and the previous one was still playing. It now checks that the song or album is the requested one, or that the track changed for a playlist, and otherwise says that it did not start.

## [1.5.0] - 2026-12-26

### Added

- Play on Spotify: a song, an album, a playlist or the usual one, on the Spotify account of whoever asks, on their phone (woken up on Android) or on a named Spotify Connect device.
- Queue songs on Spotify: adds songs to the asker's queue in the background.
- Control Spotify: next, previous, pause, resume, shuffle, repeat, volume and what is playing.

## [1.4.0] - 2026-12-20

### Added

- Travel time by road (Waze): time, distance and route with traffic, from a place or a person, with vehicle, tolls, ferries, a later departure and the delay caused by traffic.
- Directions by road (Valhalla): main roads and turns by car, motorcycle, bicycle or on foot, with warnings for tolls, ferries and limited traffic zones (ZTL), weather along the way, and with a free TomTom key for roadworks, closed roads and accidents.
- Travel time (Google): time, distance and route with traffic by car, motorcycle, walking, bicycle or public transport, from a place or a person, with tolls, highways, ferries and a later departure.
- Show a route on the phone: opens the route in Google Maps, Apple Maps or Waze on the phone of whoever asks, and they tap Start.
- Places near a point: parking, fuel, charging, pharmacies and more, with fee, hours, capacity and Telepass where OpenStreetMap has them.

## [1.3.0] - 2026-12-20

### Added

- Announce and notify: the assistant writes a sentence and sends it to speakers and phones it chooses, with allow and block lists.

## [1.2.0] - 2026-12-20

### Added

- Entity history: past states of any entity with a summary, paged, from HA External Recorder.
- Entity attribute history: past values of an attribute, from HA External Recorder.
- Recent entity history: the same for the last days with the built-in recorder, administrators only.

## [1.1.0] - 2026-12-16

### Added

- Distance to a place: straight-line distance from the person asking, or between two places.
- List batteries: battery levels of the house, lowest first.

## [1.0.0] - 2026-12-16

### Added

- Weather by city: current weather, daily and hourly forecast for any city, from Open-Meteo.
