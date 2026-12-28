from pathlib import Path
from PIL import Image, ImageDraw

OUT_DIR = Path("bcd_sprites_aod")
OUT_DIR.mkdir(parents=True, exist_ok=True)

CELL = 44
STEP = 56  # 44 px Kästchen + 12 px Abstand
HEIGHT = 4 * CELL + 3 * (STEP - CELL)  # 212 px

# AOD-Farben (RGBA): bewusst dunkel und dünn gezeichnet
AOD_ON_FILL = (0, 45, 55, 140)        # Sehr schwacher Cyan-Schimmer (oder (0, 0, 0, 0) für rein hohl)
AOD_ON_OUTLINE = (0, 145, 170, 255)   # Gedimmter Blauton aus #00DCFF
AOD_OFF_OUTLINE = (35, 42, 48, 160)   # Dezenter Rahmen für Orientierung (optional)

SPECS = {
    "hhigh": (3, [2, 1]),             # 0..2, nur Bit 2 und Bit 1
    "mhigh": (6, [4, 2, 1]),          # 0..5, Bits 4, 2, 1
    "low": (10, [8, 4, 2, 1]),        # 0..9, alle 4 Bits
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

            if is_on:
                draw.rounded_rectangle(
                    [1, y0 + 1, CELL - 2, y1 - 2],
                    radius=6,
                    fill=AOD_ON_FILL,
                    outline=AOD_ON_OUTLINE,
                    width=2,
                )
            else:
                draw.rounded_rectangle(
                    [1, y0 + 1, CELL - 2, y1 - 2],
                    radius=6,
                    fill=(0, 0, 0, 0),
                    outline=AOD_OFF_OUTLINE,
                    width=1,
                )

        img.save(OUT_DIR / f"aod_{prefix}_{val}.png")

print(f"Fertig: AOD-Sprites liegen unter {OUT_DIR.resolve()}")