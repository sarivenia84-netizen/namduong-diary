"""The AI's Secret Diary: One Brutally Honest Line

Writes the entry line to /output/entry.txt for the make.fun competition.
"""

import os

# The following line is the competition deliverable; it must stay byte-identical.
def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    line = "The boss types “asap” in 87% of tickets, but the repo's average cycle time is 6.3 days—I've stopped asking why the numbers don't match."
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
