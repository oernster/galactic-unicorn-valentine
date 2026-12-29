"""Run main.py on a PC (no Galactic Unicorn needed) and print frames as text.

Stand-in versions of Pimoroni's galactic and picographics modules live in
stubs/; they record every pixel instead of lighting LEDs.

Usage:
    python preview/preview.py [FRAMES] [FRAME_TO_PRINT ...]

Example: run 1250 frames; print frames 68, 130, 330 and 500:
    python preview/preview.py 1250 68 130 330 500

Each LED prints as one symbol, by how brightly it is lit: a space is off, then
. : + # from dim to bright.
"""

import sys

import runner

DEFAULT_FRAMES = 1250
SHADES = ".:+#"
CHANNEL_MAX = 255


def symbol(rgb):
    brightest = max(rgb)
    if brightest == 0:
        return " "
    return SHADES[brightest * (len(SHADES) - 1) // CHANNEL_MAX]


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FRAMES
    frames, _ = runner.run_main(count)
    edge = "+" + "-" * len(frames[0][0]) + "+"
    for number in [int(n) for n in sys.argv[2:]]:
        print("frame", number)
        print(edge)
        for row in frames[number]:
            print("|" + "".join(symbol(rgb) for rgb in row) + "|")
        print(edge)
    print("ran", len(frames), "frames without error")


main()
