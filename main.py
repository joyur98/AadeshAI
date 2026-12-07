import argparse

from aadesh import actions
from aadesh.config import NEEDS_CONFIRM, WAKE_WORD
from aadesh.parser import parse, parse_with_llm


def handle(text: str) -> None:
    cmd = parse(text) or parse_with_llm(text)
    if not cmd:
        print("sorry, didnt get that")
        return
    if cmd["name"] in NEEDS_CONFIRM:
        if input(f"really {cmd['name']}? (y/n) ").strip().lower() != "y":
            print("cancelled")
            return
    print(actions.run(cmd))


def text_loop() -> None:
    print("text mode, type exit to quit")
    while True:
        line = input("> ").strip()
        if line in ("exit", "quit"):
            break
        if line:
            handle(line)


def voice_loop() -> None:
    from aadesh.listener import listen_once

    print(f"voice mode, say '{WAKE_WORD}' then your command")
    while True:
        heard = listen_once().lower()
        if not heard or WAKE_WORD not in heard:
            continue
        handle(heard.split(WAKE_WORD, 1)[1].strip())


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Control your pc with voice or text")
    ap.add_argument("--mode", choices=["text", "voice"], default="text")
    args = ap.parse_args()
    voice_loop() if args.mode == "voice" else text_loop()
