from __future__ import annotations

import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw


def main() -> int:
    source = Path(sys.argv[1])
    output = Path(sys.argv[2])
    output.mkdir(parents=True, exist_ok=True)
    pages = sorted(source.glob("page-*.png"))
    if not pages:
        raise SystemExit("no rendered pages")
    per_sheet = 10
    columns = 2
    thumb_width = 510
    label_height = 28
    gap = 18
    with Image.open(pages[0]) as first:
        ratio = thumb_width / first.width
        thumb_height = round(first.height * ratio)
    for sheet_index in range(math.ceil(len(pages) / per_sheet)):
        batch = pages[sheet_index * per_sheet : (sheet_index + 1) * per_sheet]
        rows = math.ceil(len(batch) / columns)
        canvas = Image.new(
            "RGB",
            (columns * thumb_width + (columns + 1) * gap,
             rows * (thumb_height + label_height) + (rows + 1) * gap),
            "#d9dde3",
        )
        draw = ImageDraw.Draw(canvas)
        for index, path in enumerate(batch):
            row, column = divmod(index, columns)
            x = gap + column * (thumb_width + gap)
            y = gap + row * (thumb_height + label_height + gap)
            with Image.open(path) as page:
                image = page.convert("RGB").resize((thumb_width, thumb_height), Image.Resampling.LANCZOS)
            canvas.paste(image, (x, y + label_height))
            draw.text((x, y + 5), path.stem, fill="black")
        start = sheet_index * per_sheet + 1
        end = start + len(batch) - 1
        canvas.save(output / f"contact_{start:02d}_{end:02d}.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
