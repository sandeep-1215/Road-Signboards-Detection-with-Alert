from ultralytics import YOLO
import torch
import os

DATASET_PATH = "dataset"
DATA_YAML_PATH = os.path.join(DATASET_PATH, "data.yaml")

def main():

    # ---- GPU Check ----
    print("CUDA Available:", torch.cuda.is_available())
    if torch.cuda.is_available():
        print("GPU:", torch.cuda.get_device_name(0))

    # ---- Load Model ----
    model = YOLO("yolov8s.pt")

    # ---- Train ----
    model.train(
        data=DATA_YAML_PATH,
        epochs=120,
        imgsz=960,
        batch=8,
        device=0,
        workers=4,
        amp=True,

        # Augmentations
        mosaic=1.0,
        close_mosaic=10,
        degrees=3,
        scale=0.3,
        fliplr=0.5,

        # Learning
        cos_lr=True,
        patience=30,
        lr0=0.0025,
        lrf=0.1,

        # Loss tuning
        box=8.0,
        cls=0.3,
        dfl=1.5,

        name="road_sign_detection"
    )

    print("Training completed successfully.")

if __name__ == "__main__":
    main()