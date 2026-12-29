"""Report, per input line, whether its brackets are balanced and nested."""

import os

OPENERS = {40: 41, 91: 93, 123: 125}
CLOSERS = {41, 93, 125}


def balanced(line):
    stack = []
    for byte in line:
        if byte in OPENERS:
            stack.append(OPENERS[byte])
        elif byte in CLOSERS:
            if not stack or stack.pop() != byte:
                return False
    return not stack


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    answers = ["true" if balanced(line) else "false" for line in lines]
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(output_dir, out_name), "w", encoding="utf-8") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
