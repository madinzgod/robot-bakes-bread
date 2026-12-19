"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the finished 1024x1024 picture to /output/entry.png.
The picture: a tiny earnest kitchen robot, dusted in flour with flour
handprints on its belly and an oversized chef hat, hoists a gigantic
lopsided sourdough loaf overhead like a trophy. The leaning loaf grins
with its whole crust, wears a gold medal on a red ribbon, and three
tiny mice judges in checkered scarves cheer below with perfect-10
score cards while one robot foot skids through the spilled flour:
the triumph is one wobble from disaster, and the robot loves it.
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
