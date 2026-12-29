# Testing

There is no automated test suite. The check is the PC preview, which runs the real
`main.py` for as many frames as it is given.

## The check

From the repository root, with Python 3 on the PC:

```powershell
python preview/preview.py 1250
```

It passes when the exit code is `0`. PowerShell shows it with:

```powershell
$LASTEXITCODE
```

1250 frames is two whole cycles and the start of a third, so every act runs at least
twice and every change from one act to the next is covered.

## What it catches

- Any error raised by the script in that time.
- A pixel drawn off the display or at a position that is not a whole number.
- A colour with a part outside 0 to 255.
- A picture that is wrong, by printing frames and looking:
  `python preview/preview.py 1250 68 130 330 500`.

The floating hearts are random, so each run differs there. Run it a few times after
changing them.

## What it cannot catch

- Anything ordinary Python accepts but MicroPython does not.
- Colours, brightness and speed as they look on the LEDs.
- Memory use on the board.
- The brightness buttons, which the stand-in never presses.

Those need a real board.

See also [DEVELOPMENT.md](DEVELOPMENT.md) and [ARCHITECTURE.md](ARCHITECTURE.md).
