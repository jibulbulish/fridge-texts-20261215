# SPDX-License-Identifier: MIT
import os

LINE = "3am. the kale's for the person you pretend to be. they're not coming. eat the dumplings."

assert 1 <= len(LINE.encode("utf-8")) <= 160
assert LINE.strip()

out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(LINE)
