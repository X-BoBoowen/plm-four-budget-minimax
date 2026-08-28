from pathlib import Path
from PIL import Image, ImageDraw


def make_sheet(source: Path, output: Path, columns: int = 3, width: int = 390) -> None:
    pages = sorted(source.glob("page-*.png"))
    rendered = []
    for path in pages:
        image = Image.open(path).convert("RGB")
        height = round(image.height * width / image.width)
        image = image.resize((width, height), Image.Resampling.LANCZOS)
        rendered.append((path.stem, image))
    label_height = 28
    cell_height = max(image.height for _, image in rendered) + label_height
    rows = (len(rendered) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * width, rows * cell_height), "white")
    draw = ImageDraw.Draw(sheet)
    for index, (label, image) in enumerate(rendered):
        x = (index % columns) * width
        y = (index // columns) * cell_height
        sheet.paste(image, (x, y + label_height))
        draw.text((x + 8, y + 6), label, fill="black")
    output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(output, quality=92)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    make_sheet(root / "master_r2_pages", root / "master_r2_contact_sheet.png")
    candidate_pages = root / "candidate_pages"
    if candidate_pages.exists():
        make_sheet(candidate_pages, root / "candidate_contact_sheet.png")
