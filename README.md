# galactic-unicorn-valentine

A Happy Valentine's Day scene in MicroPython for the Pimoroni Galactic Unicorn (53 x 11 LEDs).

![The scene on 53 by 11 glowing LEDs: Cupid shooting an arrow into a heart, two lovebirds kissing and a scrolling HAPPY VALENTINE'S DAY!](docs/preview.gif)

The picture is drawn from the script's own frames, not filmed from a board. More at
[ernster.dev/galactic-unicorn-valentine](https://ernster.dev/galactic-unicorn-valentine/).

> **Commercial licences available.** galactic-unicorn-valentine is free and open source under the GPL-3.0. If those terms do not suit what you are building, such as a closed-source product, a commercial licence can be bought from me separately. It covers my own code; Pimoroni's firmware and MicroPython keep their own licences. See [commercial licensing](https://ernster.dev/commercial-licensing.html).

## What it shows

One cycle takes about half a minute, then starts again:

- **Cupid.** He glides in, takes aim and fires an arrow across the display at a dull
  heart. It lights up red and beats while small hearts float up around it.
- **The lovebirds.** Heart-shaped flowers grow as a blue bird and a pink bird hop in from
  each side. They meet in the middle for a kiss, with a heart beating above them.
- **The message.** HAPPY VALENTINE'S DAY! scrolls across in red, pink and white, in front
  of floating hearts.

## Who it is for

Anyone with a Galactic Unicorn and somebody to show it to. It is a decoration and nothing
more: no calendar, no sound and no Wi-Fi.

## Getting it running

Short version: Pimoroni's Galactic Unicorn firmware on the board; [Thonny](https://thonny.org/)
with its interpreter set to **MicroPython (Raspberry Pi Pico)**; open `main.py`; press Run.
Save it to the board as `main.py` to have it start on power-up.

The full setup (firmware, Thonny, choosing the interpreter, the PC preview) is in
[DEVELOPMENT.md](DEVELOPMENT.md).

The LUX + and LUX - buttons on the back set the brightness.

## Changing it

Everything tunable is a named setting near the top of `main.py`:

- **Speed:** `FRAME_MS` and the `*_FRAMES` settings (higher is slower or longer).
- **Colours:** `HEART_LIT_RGBS` is the big heart, `BIRD_RGBS` the two birds and
  `FLOWER_RGBS` the flowers; `COLOURS` holds most of the rest.
- **Pictures:** Cupid, the hearts, the birds and the flowers are text pictures, one
  character per LED; `.` is transparent, `a` is the object's own colour and `l` is its
  lighter part.
- **Message:** `MESSAGE` may only use characters that have a picture in `FONT`
  (H A P Y V L E N T I S D ' ! and space). Add a 7-row picture to `FONT` for any other,
  such as the letters of a name.

## Documents

- [DEVELOPMENT.md](DEVELOPMENT.md): setting up, running, installing and previewing.
- [ARCHITECTURE.md](ARCHITECTURE.md): how the script is put together.
- [DECISIONS-TRADEOFFS.md](DECISIONS-TRADEOFFS.md): the choices behind it.
- [TESTING.md](TESTING.md): how it is checked.

## Other scenes for the same board

- **Birthday:** a cake with candles to blow out and presents full of balloons.
  [Repo](https://github.com/oernster/galactic-unicorn-birthday) |
  [site](https://ernster.dev/galactic-unicorn-birthday/)
- **Christmas:** Santa dancing between twinkling trees while a sleigh flies over.
  [Repo](https://github.com/oernster/galactic-unicorn-xmas) |
  [site](https://ernster.dev/galactic-unicorn-xmas/)
- **Easter:** a bunny hiding painted eggs, then chicks hatching from them.
  [Repo](https://github.com/oernster/galactic-unicorn-easter) |
  [site](https://ernster.dev/galactic-unicorn-easter/)
- **Halloween:** a witch, hovering ghosts and laughing jack-o'-lanterns.
  [Repo](https://github.com/oernster/galactic-unicorn-halloween) |
  [site](https://ernster.dev/galactic-unicorn-halloween/)
- **New Year:** a countdown, a popping champagne cork and fireworks.
  [Repo](https://github.com/oernster/galactic-unicorn-new-year) |
  [site](https://ernster.dev/galactic-unicorn-new-year/)

## Supporting the project

This scene is free and stays free: no paid tier, no licence key and no feature held back
behind a donation. If it won somebody over, a donation supports my work on this and
[my other projects](https://ernster.dev).

<a href="https://www.paypal.com/ncp/payment/M7XJUDDW6MMA8"><img src="docs/donate.png" alt="Donate through PayPal" width="120"></a>

## Licence

GPL-3.0; see [LICENSE](LICENSE). Commercial licences are described at
[ernster.dev/commercial-licensing.html](https://ernster.dev/commercial-licensing.html).
