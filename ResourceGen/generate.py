from pathlib import Path
from PIL import Image, ImageDraw

OUT_DIR = Path("bcd_sprites")
OUT_DIR.mkdir(parents=True, exist_ok=True)

CELL = 44
STEP = 56  # 44 px Kästchen + 12 px Abstand
HEIGHT = 4 * CELL + 3 * (STEP - CELL)  # 212 px

# Farben (RGBA)
COLOR_ON = (0, 220, 255, 255)       # Aktives Bit
COLOR_OFF_FILL = (25, 28, 34, 180)  # Inaktives Bit (gedimmt)
COLOR_OUTLINE = (90, 100, 115, 255) # Rahmen für Lesbarkeit

SPECS = {
    "hhigh": (3, [2, 1]),           # 0..2, nur Bit 2 und Bit 1
    "mhigh": (6, [4, 2, 1]),        # 0..5, Bits 4, 2, 1
    "low": (10, [8, 4, 2, 1]),      # 0..9, alle 4 Bits
}

BIT_TO_ROW = {8: 0, 4: 1, 2: 2, 1: 3}

for prefix, (count, allowed_bits) in SPECS.items():
    for val in range(count):
        img = Image.new("RGBA", (CELL, HEIGHT), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        for bit in allowed_bits:
            row = BIT_TO_ROW[bit]
            y0 = row * STEP
            y1 = y0 + CELL
            is_on = bool(val & bit)

            fill = COLOR_ON if is_on else COLOR_OFF_FILL
            draw.rounded_rectangle(
                [0, y0, CELL - 1, y1 - 1],
                radius=6,
                fill=fill,
                outline=COLOR_OUTLINE,
                width=1,
            )

        img.save(OUT_DIR / f"{prefix}_{val}.png")

print(f"Fertig: Sprites liegen unter {OUT_DIR.resolve()}")