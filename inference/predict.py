import argparse
from pathlib import Path
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL = ROOT / "models" / "scorpiousv1.pt"

parser = argparse.ArgumentParser(description="Run SCORPIOUSv1 material detection")
parser.add_argument("source", help="Image, video, folder, or camera source accepted by Ultralytics")
parser.add_argument("--model", default=str(DEFAULT_MODEL), help="Path to a .pt or supported exported model")
parser.add_argument("--conf", type=float, default=0.25, help="Confidence threshold")
parser.add_argument("--imgsz", type=int, default=640, help="Inference image size")
parser.add_argument("--save", action="store_true", help="Save annotated predictions")
args = parser.parse_args()

model = YOLO(args.model)
results = model.predict(source=args.source, conf=args.conf, imgsz=args.imgsz, save=args.save)
for result in results:
    print(f"{result.path}: {len(result.boxes)} detection(s)")
    for box in result.boxes:
        class_id = int(box.cls.item())
        confidence = float(box.conf.item())
        print(f"  {model.names[class_id]}: {confidence:.3f}")
