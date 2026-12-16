# ha-blueprints

[![Validate](https://github.com/Matzaptor/ha-blueprints/actions/workflows/validate.yml/badge.svg)](https://github.com/Matzaptor/ha-blueprints/actions/workflows/validate.yml)
[![License](https://img.shields.io/github/license/Matzaptor/ha-blueprints)](LICENSE)

Home Assistant blueprints that give an LLM conversation agent new abilities through Assist.

## Blueprints

| Blueprint | What it does | Install |
|---|---|---|
| [Weather by city](weather_by_city/) | Current weather and forecast for any city in the world | [Instructions](weather_by_city/README.md#install) |

## Requirements

- Home Assistant. Tested on 2026.12.
- An LLM-based conversation agent (Claude, ChatGPT, Gemini...). The built-in Assist agent does not
  use these scripts.

Some blueprints need a few lines of YAML configuration: each folder says which.

## Contributing

Bug reports and ideas are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). Report vulnerabilities
privately, as described in [SECURITY.md](SECURITY.md).

## License

[Apache 2.0](LICENSE).
