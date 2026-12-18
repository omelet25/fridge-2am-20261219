"""Write the fridge's one-line family group-chat message."""

import os

LINE = (
    "Family update, fourth 2 AM opening: cheesecake on their chin, "
    "and they're asking the yogurt for an alibi."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
