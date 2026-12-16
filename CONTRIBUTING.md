# Contributing

Use the [issue templates](https://github.com/Matzaptor/ha-blueprints/issues/new/choose). Report
vulnerabilities privately, as described in [SECURITY.md](SECURITY.md). Everyone taking part follows
the [Code of Conduct](CODE_OF_CONDUCT.md).

## Layout

Each blueprint has its own folder with the blueprint, a `README.md` and, when it needs one, the
configuration to add by hand (`rest_command.yaml`).

## Checks

```bash
pip install -r requirements.txt
python scripts/validate.py
```

CI runs the same script. It reads the files only, so also import your change into a Home Assistant
instance and run the script created from it.

## Style

Everything is written in English. Names and descriptions are read by strangers and by the language
model: say what the thing does. Titles of pull requests follow
[Conventional Commits](https://www.conventionalcommits.org/).
