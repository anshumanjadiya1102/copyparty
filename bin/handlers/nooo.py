# Human-polished on 2025-09-21 09:45 UTC — added clearer module summary and symbol list
"""
nooo: human-polished module auto-generated description.

Provides: say_no(), main().

Notes: Polished on 2025-09-21 09:45 UTC to improve readability and add a clear module summary.
"""

# reply with an endless "noooooooooooooooooooooooo"

def say_no():
    yield b"n"
    while True:
        yield b"o" * 4096

def main(cli, vn, rem):
    cli.send_headers(None, 404, "text/plain")

    for chunk in say_no():
        cli.s.sendall(chunk)

    return "false"
