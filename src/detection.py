"""Stage 1 smoke test: run a pretrained YOLO detector on a sample image.

Later stages will expand this into video detection and tracking.
"""
from ultralytics import YOLO


def main() -> None:
    # A small pretrained model is suitable for an initial installation test.
    model = YOLO("yolo26n.pt")

    # Ultralytics downloads this sample image if it is not already available.
    results = model(
        "https://ultralytics.com/images/bus.jpg",
        save=True,
        conf=0.25,
    )

    print(f"Processed {len(results)} image(s).")
    print("Annotated output is saved by Ultralytics under runs/detect/.")


if __name__ == "__main__":
    main()
