from __future__ import annotations

import argparse
from pathlib import Path
import sys

try:
    import cv2
except Exception as exc:
    print(f"Failed to import cv2: {exc}")
    sys.exit(1)


def check_image(image_path: Path) -> bool:
    print(f"Checking test image: {image_path}")
    if not image_path.exists():
        print("Test image not found.")
        return False

    image = cv2.imread(str(image_path))
    if image is None:
        print("OpenCV could not read the test image.")
        return False

    print(f"Test image loaded successfully: shape={image.shape}")
    return True


def check_camera() -> bool:
    print("Checking camera index 0...")
    camera = cv2.VideoCapture(0)
    if not camera.isOpened():
        print("Camera not available on this host.")
        return False

    success, frame = camera.read()
    camera.release()
    if not success:
        print("Camera opened, but no frame could be read.")
        return False

    print(f"Camera frame captured successfully: shape={frame.shape}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Pallets camera test")
    parser.add_argument("--image", default="test_image.jpg", help="Path to the reference test image")
    args = parser.parse_args()

    print(f"OpenCV version: {cv2.__version__}")
    image_ok = check_image(Path(args.image))
    camera_ok = check_camera()

    if image_ok or camera_ok:
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
