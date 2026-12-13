from pathlib import Path
from ultralytics import YOLO

MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "scorpiousv1.pt"

if not MODEL_PATH.is_file():
    raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

model = YOLO(str(MODEL_PATH))
print("SCORPIOUSv1 model loaded")
print("Model classes:")
for class_id, class_name in model.names.items():
    print(f"{class_id}: {class_name}")
