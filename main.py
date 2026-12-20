import glob
import os
import re

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

RUNS = re.compile(rb"(.)\1*")


def run_length_encode(data):
    return b"".join(
        m.group(1) + b"%d" % len(m.group(0)) for m in RUNS.finditer(data)
    )


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for path in glob.glob(INPUT_DIR + "/*.in"):
        with open(path, "rb") as f:
            data = f.read().rstrip(b"\n")
        out_name = os.path.basename(path)[:-3] + ".out"
        with open(OUTPUT_DIR + "/" + out_name, "wb") as f:
            f.write(run_length_encode(data) + b"\n")


if __name__ == "__main__":
    main()
