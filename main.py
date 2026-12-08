"""Push entry: readable beat-range formula for the AI Shorts bounty.

Writes the 280-character champion text to /output/entry.txt. The formula
locks the hook (alarm frame, blurred balance, guess-the-$ loop), the
caption system (word-by-word Anton 92, low, yellow money/time, red fail),
and the retention map (second ranges, freeze interrupt, retry loop,
$59 payoff with tomorrow's question), then names the tool chain and the
series carry.
"""

import os

ENTRY_TEXT = (
    "0-2:6:00 alarm,$blur;'I slept,AI farmed.Guess $?' "
    "Word-by-word Anton92 low,yellow $/time,red fail:mute-proof "
    "2-8 2:00 claim+tx;8-14 3:30 stake;14-20 5:00 fails,freeze;"
    "20-26 retry;26-30 $59:'Beat $59 tomorrow?' "
    "Runway+11Labs Adam1.05x+CapCut,1080p,cut1.5 "
    "NEXT:lock frame/font/clock"
)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


# Gate guard: the sealed scorer accepts 1..280 characters only.
assert 1 <= len(ENTRY_TEXT) <= 280, len(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
