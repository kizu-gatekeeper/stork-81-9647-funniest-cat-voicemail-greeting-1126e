"""Entry program for the make.fun "Funniest Cat Voicemail Greeting" bounty.

It writes a single funny voicemail greeting a cat would record to
entry.txt inside the output directory make.fun hands it through
MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "You\u2019ve reached the cat. I\u2019m asleep on your keyboard, so leave a message I\u2019ll ignore in a language I don\u2019t speak. Meow."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
