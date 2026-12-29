# Architecture

One MicroPython script, `main.py`, with a few PC tools beside it that run the same script.

## Rules it keeps

- **`main.py` stands alone.** It imports only MicroPython's own modules and Pimoroni's
  `galactic` and `picographics`, so installing it is copying one file.
- **Settings at the top.** Speeds, colours, pictures and text are named settings above the
  code.
- **Every pen is made once, at the start.** No frame creates one.
- **Nothing is drawn off the display.** Every single pixel goes through `dot()`, which
  skips anything outside 53 x 11, so Cupid, the birds and the message can come and go at
  the edges. The preview's stand-in display fails on a pixel that is off it.
- **The tools never copy the script.** The preview and the pictures come from running
  `main.py` itself.

## One cycle

`main()` repeats three acts, each a loop that draws one frame at a time:

| Act | What it draws |
| --- | --- |
| `cupid()` | Cupid gliding in, the arrow's flight and the heart, dull then lit. |
| `lovebirds()` | The flowers growing, the birds meeting and the heart above their kiss. |
| `message()` | Dim floating hearts and the scrolling text. |

Each frame is drawn back to front, so later things cover earlier ones: the big heart goes on
after the arrow, which is what makes the arrow stick into it. `start_frame()` clears the
display; `show()` adds the ground, reads the brightness buttons, puts the frame on the
LEDs and sleeps for whatever is left of `FRAME_MS`.

## The parts

- `HIT_FRAME` and `KISS_FRAME`: worked out from the distances and speeds, so moving the
  heart or changing the arrow's speed keeps the timing right.
- `FloatingHearts`: the small hearts that rise, sway and leave at the top. All three acts
  use it, each with its own set.
- `pens_with()`: the usual colours plus an object's own, which lets one picture serve every
  heart, flower and bird.
- `BIRD_FACING_LEFT`: the bird's picture mirrored at the start, so there is only one to edit.
- `build_text()`: turns the message into lit pixels from `FONT`, once, at the start.

## The PC tools

`preview/runner.py` puts `preview/stubs/` ahead of everything else on the import path,
replaces MicroPython's clock with one that never moves and runs `main.py` until it has the
number of frames asked for. `preview.py` prints those frames; `render.py` draws them as LEDs.

See also [DECISIONS-TRADEOFFS.md](DECISIONS-TRADEOFFS.md), [DEVELOPMENT.md](DEVELOPMENT.md)
and [TESTING.md](TESTING.md).
