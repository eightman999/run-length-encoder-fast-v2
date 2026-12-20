# Run-length encode each input file: one compiled regex finds every
# maximal run of a repeated letter, each run becomes the letter plus
# its length formatted as bytes, and the pieces are joined once; a
# run of length one is still written with an explicit count of 1.
import os, re, glob

I = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
O = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(O, exist_ok=True)
FIND = re.finditer
for f in glob.glob(I + "/*.in"):
    d = open(f, "rb").read().rstrip(b"\n")
    parts = [m.group(1) + b"%d" % (m.end() - m.start()) for m in FIND(rb"(.)\1*", d)]
    open(O + "/" + os.path.basename(f)[:-3] + ".out", "wb").write(b"".join(parts) + b"\n")
