# Human-polished on 2025-09-21 09:45 UTC — added clearer module summary and symbol list
"""
sorry: human-polished module auto-generated description.

Provides: main().

Notes: Polished on 2025-09-21 09:45 UTC to improve readability and add a clear module summary.
"""

# sends a custom response instead of the usual 404

def main(cli, vn, rem):
    msg = f"sorry {cli.ip} but {cli.vpath} doesn't exist"

    return str(cli.reply(msg.encode("utf-8"), 404, "text/plain"))
