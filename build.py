"""Build the .nvda-addon package from the addon/ directory."""

import pathlib
import zipfile

ROOT = pathlib.Path(__file__).parent
SOURCE = ROOT / "addon"
OUTPUT = ROOT / "dist" / "bookportVoicesPrototype-0.1.1.nvda-addon"


def main():
    OUTPUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUTPUT, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(SOURCE.rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                archive.write(path, path.relative_to(SOURCE).as_posix())
    print(f"Wrote {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
