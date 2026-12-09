#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook entry generator.

Writes a deterministic playbook to /output/entry.txt using only the
Python standard library.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

LINES = (
    "Graduation Deposit Desk: $500 in 72h, $0 spent",
    (
        "Buyer: graduation makeup artists/photo studios by one university "
        "in Dec peak; pain: DM bookings ghost, 5am slots empty, "
        "no deposit taken."
    ),
    (
        "H0-4 Solo dev + AI builds: Tally form (package, date, $30 deposit "
        "via Stripe/Wise) + Google Sheet tracker + WhatsApp reminders. "
        "Demo with one studio's real Instagram prices."
    ),
    (
        "H4-12 Instagram/Google Maps: DM 80 MUAs/studios posting "
        "#MUAWisuda/#FotoWisuda this week: 'I built your graduation "
        "booking page: clients pick a package, pay $30 deposit, no-shows "
        "stop costing you a slot. Free setup; I take $10 only per deposit "
        "collected. Want the demo with your prices?'"
    ),
    (
        "H12-24 Onboard 10 yeses by 20-min WhatsApp calls; each posts link "
        "in Stories+bio, sends it to every DM inquiry: 'Pick your package "
        "and lock your slot here: [link]'"
    ),
    (
        "H24-72 10 studios x 5 deposits x $10 = $500, paid daily by "
        "Wise/Stripe as deposits clear. Under 5 deposits, they pay $0 and "
        "keep the page: they risk nothing, you risk time only."
    ),
)


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text("\n".join(LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
