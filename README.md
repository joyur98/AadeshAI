# Aadesh

Aadesh is a small assistant that lets you control your laptop or PC with voice or text commands. You say (or type) something like "open chrome" or "take a screenshot" and it just does it. The name means "command" in Nepali.

We started this as a university project and its still early, so some stuff is rough and a lot of features are not done yet.

## What it can do right now

- Open apps
- Search google
- Type text where your cursor is
- Take screenshots
- Volume up, down and mute
- Lock the screen
- Shutdown and restart (asks you first)

Works on Windows, mac and linux, but we mostly tested on Windows so linux might act weird.

## How it works

1. Voice mode listens to the mic and waits for the wake word (default is "aadesh"). Text mode just reads what you type.
2. The sentence goes to the parser which turns it into a command.
3. The command is run by one of the functions in `actions.py`.

The parser is only regex rules for now. We want to add an LLM fallback so it can understand more natural sentences, there is a placeholder for it in `parser.py`.

## Project structure

```
aadesh/
  aadesh/
    actions.py    # the things that actually control the pc
    config.py     # settings from .env
    listener.py   # mic and speech to text
    parser.py     # sentence to command
  tests/
  main.py         # entry point
```

## Getting started

You need Python 3.9 or newer.

```bash
git clone https://github.com/<your-username>/aadesh.git
cd aadesh
python -m venv .venv
source .venv/bin/activate      # on windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Run in text mode:

```bash
python main.py
```

Run in voice mode:

```bash
python main.py --mode voice
```

Note: PyAudio can be annoying to install. On Windows `pip install pyaudio` usually works, on mac you need `brew install portaudio` first, on ubuntu `sudo apt install portaudio19-dev`.

Voice mode uses the google speech api so you need internet for it.

## Example commands

```
open notepad
search for kathmandu weather
type hello world
take a screenshot
volume up
lock the screen
```

## Tests

```bash
python -m unittest discover tests
```

## Safety

This thing can type, open apps and shut down your machine so be careful. Dangerous commands ask for confirmation in text mode. Dont leave voice mode running in a crowded room, someone can say the wake word and run commands.

## Roadmap

- [ ] LLM fallback for sentences the rules cant handle
- [ ] Nepali language support
- [ ] Better volume control (exact percentage)
- [ ] Window management (minimize, switch, close)
- [ ] Simple GUI
- [ ] Offline speech recognition
- [ ] Custom commands from a config file

## Contributing

Contributions are welcome. Fork it, make a branch, and open a pull request. If you find a bug just open an issue and tell what os you are on.

## Team

Built at Kathmandu University by:

- Name 1
- Name 2
- Name 3
- Name 4

## License

MIT, see the LICENSE file.
