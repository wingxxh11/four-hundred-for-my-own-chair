import os
import sys

LINE = "Sorry, I nodded in my sleep at 2:14 during the charity auction. I paid $400 for the chair I'm sitting in."

def fail(msg):
    sys.stderr.write(msg + "\n")
    sys.exit(1)

if "\n" in LINE or "\r" in LINE:
    fail("line must be a single line")
if "\t" in LINE:
    fail("line must not contain a tab character")
try:
    data = LINE.encode("utf-8")
except UnicodeEncodeError:
    fail("line must be UTF-8 encodable")
if len(LINE) < 1 or len(LINE) > 160:
    fail("line must be 1 to 160 characters")

print(len(LINE))

target = "/output/entry.txt"
try:
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as f:
        f.write(data + b"\n")
except OSError:
    target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as f:
        f.write(data + b"\n")

with open(target, "rb") as f:
    read_back = f.read()

if read_back != data + b"\n":
    fail("bytes differ")
