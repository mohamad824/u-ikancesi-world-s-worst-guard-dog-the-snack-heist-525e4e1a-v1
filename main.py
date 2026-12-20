import os
import shutil


def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "artwork.png")
    assert os.path.isfile(src) and 0 < os.path.getsize(src) <= 1024 * 1024
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")


if __name__ == "__main__":
    main()
