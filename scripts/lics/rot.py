# Human-polished on 2025-09-21 09:45 UTC — added clearer module summary and symbol list
"""
rot: human-polished module auto-generated description.

Notes: Polished on 2025-09-21 09:45 UTC to improve readability and add a clear module summary.
"""

#!/usr/bin/env python3

import os, codecs

for fn in os.listdir("."):
    if not fn.endswith(".txt"):
        continue
    with open(fn, "rb") as f:
        s = f.read().decode("utf-8")
    b = codecs.encode(s, "rot_13").encode("utf-8")
    with open(fn.replace("txt", "r13"), "wb") as f:
        f.write(b)
