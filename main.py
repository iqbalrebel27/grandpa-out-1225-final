"""Copy entry.jpg to the make.fun output directory as entry.png (stdlib only)."""
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.jpg"
    out_root = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_root:
        dest_dir = Path(out_root) / "output"
    else:
        dest_dir = here / "output"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    if not src.is_file():
        raise FileNotFoundError(f"Missing entry image: {src}")
    shutil.copyfile(src, dest)
    print(f"Wrote {dest}")


if __name__ == "__main__":
    main()
