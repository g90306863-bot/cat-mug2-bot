"""The Cat Clearly Did Not Knock Over That Mug.

Writes one square picture (1024x1024 JPEG bytes) to entry.png in
MAKEFUN_OUTPUT_DIR (default /output): an orange tabby sitting calmly
beside a toppled red coffee mug, wide innocent eyes on the camera,
one paw still raised, coffee spilled with a paw-print trail leading
straight to its other, coffee-stained paw.
"""
import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
