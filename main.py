"""Cat on keyboard denial entry for a make.fun bounty.

Copies the generated entry.png (1024x1024, under 1 MiB: a cat caught
sitting on a keyboard, paw still on the keys, innocent denying face,
gibberish glowing on the monitor) to the output directory.
Revised after a local run: PNG size inside the 1 MiB cap.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dst):
        shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    assert 0 < size <= 1024 * 1024, "entry.png must be at most 1 MiB"
    print(f"entry.png written ({size} bytes)")


if __name__ == "__main__":
    main()
