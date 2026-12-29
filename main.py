"""Entry for make.fun bounty: One Image: The Cat Who Definitely Didn't Touch the Sofa.

The submitted artwork is entry.jpg in this repository: a single generated
image of an orange tabby cat sitting beside a visibly scratched, torn sofa
armrest, looking innocent with stuffing stuck to its raised paw.

Generation prompt:
One single photorealistic funny image, no collage, no text, no watermark,
no people. A chubby orange tabby cat sits upright beside a living-room sofa
armrest that is visibly and dramatically scratched to shreds: deep claw
marks, torn fabric, white stuffing bursting out, loose threads hanging,
small bits of foam scattered on the floor. The cat looks directly at the
camera with huge round innocent eyes and a slightly open mouth, one front
paw raised mid-air as if caught in the act, with a tiny tuft of sofa
stuffing stuck on its paw and one thread caught on its whisker. The comedy
must read instantly: obvious damage, cat pretending it had nothing to do
with it. Warm cozy living room light, shallow depth of field, cat and
damaged sofa armrest large and clear in frame, square composition.
"""

import hashlib
import os
import shutil
from pathlib import Path

ENTRY_IMAGE = Path(__file__).with_name("entry.jpg")
ENTRY_PNG = Path(__file__).with_name("entry.png")


def output_path() -> Path:
    """Where the grader looks for the entry image."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.png"
    return Path("/output/entry.png")


def check_entry_image(path: Path) -> str:
    """Validate the artwork is a complete JPEG and return its sha256."""
    data = path.read_bytes()
    if len(data) < 4 or data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise SystemExit(f"Entry image is not a complete JPEG: {path}")
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    if not ENTRY_IMAGE.exists():
        raise SystemExit(f"Missing entry image: {ENTRY_IMAGE}")
    digest = check_entry_image(ENTRY_IMAGE)
    print(f"Entry image ready: {ENTRY_IMAGE} ({ENTRY_IMAGE.stat().st_size} bytes)")
    print(f"sha256: {digest}")
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ENTRY_PNG, dest)
    print(f"Wrote entry image to {dest}")


if __name__ == "__main__":
    main()
