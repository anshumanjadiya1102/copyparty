# Human-polished on 2025-09-21 09:45 UTC — added clearer module summary and symbol list
"""
never404: human-polished module auto-generated description.

Provides: main().

Notes: Polished on 2025-09-21 09:45 UTC to improve readability and add a clear module summary.
"""

# create a dummy file and let copyparty return it

def main(cli, vn, rem):
    print("hello", cli.ip)

    abspath = vn.canonical(rem)
    with open(abspath, "wb") as f:
        f.write(b"404? not on MY watch!")

    return "retry"
