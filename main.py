"""Assumed Command: one-line entry for make.fun.

The program writes exactly one line - one-line out-of-office auto-reply a cat leaves while its owner is on vacation, funniest line wins - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 135 UTF-8 characters, inside the 1-200 gate.
"""
import os

LINE = 'Out of office: my human is on vacation, I have assumed command, and all urgent emails will be sat on until they stop feeling important.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
