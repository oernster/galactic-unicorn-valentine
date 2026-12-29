# Cupid firing an arrow into a heart, two lovebirds meeting for a kiss,
# floating hearts and a scrolling Happy Valentine's Day message
# for the Pimoroni Galactic Unicorn (53 x 11 LEDs), MicroPython.
# Brightness: the LUX + and LUX - buttons on the back.

import math
import random
import time

from galactic import GalacticUnicorn
from picographics import DISPLAY_GALACTIC_UNICORN, PicoGraphics

gu = GalacticUnicorn()
graphics = PicoGraphics(display=DISPLAY_GALACTIC_UNICORN)
WIDTH = GalacticUnicorn.WIDTH
HEIGHT = GalacticUnicorn.HEIGHT

# ---- Timing (one frame is FRAME_MS milliseconds) ----
FRAME_MS = 50
CUPID_FRAMES = 200          # frames of Cupid and the heart
CUPID_STEP_FRAMES = 2       # frames per one-pixel glide on to the display
CUPID_BOB_FRAMES = 10       # frames Cupid spends up, then down
SHOOT_FRAME = 60            # frame the arrow leaves the bow on
BEAT_FRAMES = 9             # frames a heart stays large, then small
BIRD_FRAMES = 210           # frames of the lovebirds
BIRD_STEP_FRAMES = 3        # frames per one-pixel bird step
GROW_FRAMES = 8             # frames between flower growth steps
FLOAT_GAP_FRAMES = 9        # frames between one small heart and the next
TEXT_STEP_FRAMES = 1        # frames per one-pixel message move
TEXT_SHIMMER_FRAMES = 8     # frames between letter colour changes

# ---- Look ----
MESSAGE = "HAPPY VALENTINE'S DAY!"
LETTER_GAP = 1              # blank columns between letters
START_BRIGHTNESS = 0.5
BRIGHTNESS_STEP = 0.01

# ---- Movement ----
ARROW_SPEED = 1             # pixels per frame
FLOAT_SPEED = 0.16          # pixels a small heart rises each frame
FLOAT_SWAY = 1.0            # pixels it drifts to each side
FLOAT_TURN = 0.12           # how quickly it does so, in radians per frame

# One character per LED; "." is transparent.
COLOURS = {
    "Y": (255, 180, 20),    # Cupid's curls
    "S": (255, 130, 75),    # Cupid's skin
    "K": (30, 0, 30),       # eyes
    "W": (190, 190, 215),   # Cupid's wings
    "N": (120, 140, 255),   # Cupid's nappy
    "B": (170, 85, 15),     # bow
    "t": (70, 70, 80),      # bow string
    "f": (255, 60, 140),    # arrow feathers
    "-": (170, 170, 170),   # arrow shaft
    "A": (255, 200, 40),    # arrow head
    "o": (255, 150, 0),     # beaks and feet
    "g": (0, 100, 15),      # stems
}
GROUND_RGBS = [(60, 8, 30), (38, 6, 45)]    # columns take these in turn
HEART_DULL_RGBS = ((48, 12, 26), (70, 24, 40))      # heart, then its shine
HEART_LIT_RGBS = ((255, 0, 40), (255, 130, 160))
FLOAT_RGBS = [(255, 20, 80), (255, 70, 150), (190, 40, 255)]
FAR_FLOAT_RGBS = [(75, 0, 25), (55, 0, 60)]
FLOWER_RGBS = [(255, 0, 50), (255, 80, 160)]
BIRD_RGBS = [((0, 110, 255), (150, 200, 255)),      # each bird, then its chest
             ((255, 50, 130), (255, 190, 210))]
TEXT_RGBS = [(255, 20, 60), (255, 90, 160), (255, 255, 255), (255, 90, 160)]

CUPID = [
    "...YYY.....",
    "...YSKS....",
    "WW.SSSS.tB.",
    "WWW.SS..t.B",
    ".WWSSSSSS.B",
    "..WSSS..t.B",
    "...NNN..tB.",
    "...S.S.....",
    "..S...S....",
]
ARROW = ["f---A"]
# "a" is a heart, flower or bird in its own colour; "l" is its lighter part.
HEART_LARGE = [
    ".aaa...aaa.",
    "alaaa.aaaaa",
    "alaaaaaaaaa",
    "aaaaaaaaaaa",
    ".aaaaaaaaa.",
    "..aaaaaaa..",
    "...aaaaa...",
    "....aaa....",
    ".....a.....",
]
HEART_SMALL = [
    "...........",
    "..aa...aa..",
    ".alaa.aaaa.",
    ".aaaaaaaaa.",
] + HEART_LARGE[4:]         # the lower rows are the same
KISS_LARGE = [
    "aa.aa",
    "aaaaa",
    ".aaa.",
    "..a..",
]
KISS_SMALL = [".....", ".a.a."] + KISS_LARGE[2:]
FLOATING = [
    "a.a",
    "aaa",
    ".a.",
]
FLOWER = FLOATING + [".g.", ".gg", ".g."]     # a heart on a stem
BIRD = [
    "..aaa.",
    "..aaKa",
    "a.aaao",
    "aaalla",
    ".aall.",
    "..o.o.",
]
BIRD_FACING_LEFT = ["".join(reversed(row)) for row in BIRD]

# 7-row font with just the letters the message needs; "#" is lit.
FONT = {
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "V": ["#...#", "#...#", "#...#", "#...#", ".#.#.", ".#.#.", "..#.."],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "'": ["#", "#", ".", ".", ".", ".", "."],
    "!": ["#", "#", "#", "#", "#", ".", "#"],
    " ": ["..", "..", "..", "..", "..", "..", ".."],
}
FONT_H = len(FONT["H"])

# ---- Layout ----
GROUND_Y = HEIGHT - 1
CUPID_W = len(CUPID[0])
CUPID_X = 3                 # where Cupid stops to take aim
ARROW_X = 7                 # columns from Cupid's left edge: across the bow
ARROW_Y = 4                 # the row of Cupid's outstretched arm
HEART_X = 34
HIT_X = HEART_X - 2         # the arrow stops with its head inside the heart
HIT_FRAME = SHOOT_FRAME + (HIT_X - CUPID_X - ARROW_X) // ARROW_SPEED
BIRD_W = len(BIRD[0])
BIRD_Y = GROUND_Y - len(BIRD)
MEET_X = WIDTH // 2         # the birds' beaks touch just left of this column
KISS_FRAME = MEET_X * BIRD_STEP_FRAMES
KISS_X = MEET_X - len(KISS_LARGE[0]) // 2
FLOWER_XS = (2, 9, 16, 34, 41, 48)
FLOAT_W = len(FLOATING[0])
TEXT_Y = (GROUND_Y - FONT_H + 1) // 2   # centred in the sky


def pen(rgb):
    return graphics.create_pen(*rgb)


# Every pen is made once, here, so that no frame has to make one.
PENS = {ch: pen(rgb) for ch, rgb in COLOURS.items()}
BLACK = pen((0, 0, 0))
GROUND_PENS = [pen(rgb) for rgb in GROUND_RGBS]
TEXT_PENS = [pen(rgb) for rgb in TEXT_RGBS]


def pens_with(main_rgb, light_rgb=None):
    """The usual pens, plus an object's own colour and its lighter part."""
    pens = dict(PENS)
    pens["a"] = pen(main_rgb)
    pens["l"] = pen(light_rgb or main_rgb)
    return pens


HEART_DULL_PENS = pens_with(*HEART_DULL_RGBS)
HEART_LIT_PENS = pens_with(*HEART_LIT_RGBS)
FLOAT_PENS = [pens_with(rgb) for rgb in FLOAT_RGBS]
FAR_FLOAT_PENS = [pens_with(rgb) for rgb in FAR_FLOAT_RGBS]
FLOWER_PENS = [pens_with(rgb) for rgb in FLOWER_RGBS]
BIRD_PENS = [pens_with(*rgbs) for rgbs in BIRD_RGBS]


def build_text(text):
    """Lit pixels of some text as (x, y, letter number), plus its width."""
    pixels = []
    x = 0
    for number, letter in enumerate(text):
        glyph = FONT[letter]
        for dy, row in enumerate(glyph):
            for dx, ch in enumerate(row):
                if ch == "#":
                    pixels.append((x + dx, dy, number))
        x += len(glyph[0]) + LETTER_GAP
    return pixels, x - LETTER_GAP


MESSAGE_PIXELS, MESSAGE_W = build_text(MESSAGE)


def dot(x, y):
    """Light one LED in the current pen; anything off the display is skipped."""
    px = round(x)
    py = round(y)
    if 0 <= px < WIDTH and 0 <= py < HEIGHT:
        graphics.pixel(px, py)


def draw_sprite(rows, x, y, pens=PENS):
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            if ch in pens:
                graphics.set_pen(pens[ch])
                dot(x + dx, y + dy)


def start_frame():
    """Clear the display; answers when the frame began, for show()."""
    started = time.ticks_ms()
    graphics.set_pen(BLACK)
    graphics.clear()
    return started


def draw_ground():
    for x in range(WIDTH):
        graphics.set_pen(GROUND_PENS[x % len(GROUND_PENS)])
        dot(x, GROUND_Y)


class FloatingHearts:
    """Small hearts that rise from the ground, swaying, until they are gone."""

    def __init__(self, palette):
        self.palette = palette
        self.hearts = []

    def draw(self, frame, first_x=0):
        """Move and draw them; now and then start one, from first_x rightwards."""
        for heart in self.hearts:
            heart[1] -= FLOAT_SPEED
        self.hearts = [h for h in self.hearts if h[1] > -len(FLOATING)]
        if frame % FLOAT_GAP_FRAMES == 0:
            x = random.randrange(first_x, WIDTH - FLOAT_W + 1)
            self.hearts.append([x, GROUND_Y, random.choice(self.palette)])
        for x, y, pens in self.hearts:
            sway = FLOAT_SWAY * math.sin(frame * FLOAT_TURN + x)
            draw_sprite(FLOATING, x + sway, y, pens)


def check_buttons():
    if gu.is_pressed(GalacticUnicorn.SWITCH_BRIGHTNESS_UP):
        gu.adjust_brightness(BRIGHTNESS_STEP)
    if gu.is_pressed(GalacticUnicorn.SWITCH_BRIGHTNESS_DOWN):
        gu.adjust_brightness(-BRIGHTNESS_STEP)


def show(started):
    """Add the ground, put the frame on the LEDs; wait out the rest of its time."""
    draw_ground()
    check_buttons()
    gu.update(graphics)
    spent = time.ticks_diff(time.ticks_ms(), started)
    time.sleep_ms(max(0, FRAME_MS - spent))


def is_beat(frame):
    return (frame // BEAT_FRAMES) % 2 == 0


def cupid():
    """Cupid glides in and fires; the dull heart lights up and beats."""
    floating = FloatingHearts(FLOAT_PENS)
    for frame in range(CUPID_FRAMES):
        started = start_frame()
        hit = frame >= HIT_FRAME
        if hit:
            floating.draw(frame, CUPID_X + CUPID_W)
        x = min(frame // CUPID_STEP_FRAMES - CUPID_W, CUPID_X)
        # Cupid holds still from taking aim until the arrow lands.
        y = (frame // CUPID_BOB_FRAMES) % 2 if hit else 0
        draw_sprite(CUPID, x, y)
        flown = max(0, frame - SHOOT_FRAME) * ARROW_SPEED
        draw_sprite(ARROW, min(x + ARROW_X + flown, HIT_X), ARROW_Y)

        heart = HEART_LARGE if hit and is_beat(frame - HIT_FRAME) else HEART_SMALL
        draw_sprite(heart, HEART_X, 0, HEART_LIT_PENS if hit else HEART_DULL_PENS)
        show(started)


def lovebirds():
    """Two birds hop in from each side among the flowers and meet for a kiss."""
    floating = FloatingHearts(FAR_FLOAT_PENS)
    for frame in range(BIRD_FRAMES):
        started = start_frame()
        kissing = frame >= KISS_FRAME
        if kissing:
            floating.draw(frame)
        grown = min(frame // GROW_FRAMES, len(FLOWER))
        for number, x in enumerate(FLOWER_XS):
            draw_sprite(FLOWER[:grown], x, GROUND_Y - grown,
                        FLOWER_PENS[number % len(FLOWER_PENS)])
        steps = min(frame // BIRD_STEP_FRAMES, MEET_X)
        lift = 0 if kissing else steps % 2
        draw_sprite(BIRD, steps - BIRD_W, BIRD_Y - lift, BIRD_PENS[0])
        draw_sprite(BIRD_FACING_LEFT, WIDTH - 1 - steps, BIRD_Y - lift, BIRD_PENS[1])
        if kissing:
            kiss = KISS_LARGE if is_beat(frame - KISS_FRAME) else KISS_SMALL
            draw_sprite(kiss, KISS_X, 0, HEART_LIT_PENS)
        show(started)


def message():
    """The message scrolls right to left in front of dim floating hearts."""
    floating = FloatingHearts(FAR_FLOAT_PENS)
    text_x = WIDTH
    frame = 0
    while text_x >= -MESSAGE_W:
        started = start_frame()
        floating.draw(frame)
        shimmer = frame // TEXT_SHIMMER_FRAMES
        for dx, dy, number in MESSAGE_PIXELS:
            if 0 <= text_x + dx < WIDTH:
                graphics.set_pen(TEXT_PENS[(number + shimmer) % len(TEXT_PENS)])
                dot(text_x + dx, TEXT_Y + dy)
        show(started)
        frame += 1
        if frame % TEXT_STEP_FRAMES == 0:
            text_x -= 1


def main():
    gu.set_brightness(START_BRIGHTNESS)
    while True:
        cupid()
        lovebirds()
        message()


main()
