import glob
import os
import re

IN_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT_DIR, exist_ok=True)

RUN = re.compile(rb"(.)\1*")

for path in glob.glob(IN_DIR + "/*.in"):
    data = open(path, "rb").read().rstrip(b"\n")
    encoded = b"".join(
        match.group(1) + b"%d" % (match.end() - match.start())
        for match in RUN.finditer(data)
    )
    out_name = os.path.basename(path)[:-3] + ".out"
    open(OUT_DIR + "/" + out_name, "wb").write(encoded + b"\n")
