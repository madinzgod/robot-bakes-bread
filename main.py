"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the finished 1024x1024 picture to /output/entry.png.
The picture: a tiny earnest kitchen robot, dusted in flour with flour
handprints on its belly and an oversized chef hat, straining on tiptoe
on a floury wooden table as it hoists a hilariously lopsided sourdough
loaf three times its own size. The loaf leans like a tower, wears a
gold medal, and its crooked scoring slash grins, while one tiny mouse
in a checkered scarf holds up a perfect-10 score card. One robot foot
slips in the spilled flour: the triumph is one wobble from disaster.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.jpg")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert 0 < size <= 1024 * 1024, size
    print(f"wrote {dst} ({size} bytes)")


if __name__ == "__main__":
    main()
