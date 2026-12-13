"""Reproduce the recorded SCORPIOUSv1 GPU fine-tuning configuration.

Requires the prepared dataset in YOLO format and the CPU_TEST checkpoint used
as the initialization checkpoint in the recorded Kaggle training cell.
"""
from pathlib import Path
from ultralytics import YOLO

ROOT = Path(__file__).resolve().parents[1]
DATA_YAML = Path("dataset/data.yaml")  # Create from your prepared dataset; see README.
INITIAL_CHECKPOINT = ROOT / "models" / "checkpoints" / "SCORPIOUSv1_CPU_TEST_best.pt"
PROJECT = ROOT / "training_runs"

if not DATA_YAML.is_file():
    raise FileNotFoundError(f"Dataset YAML not found: {DATA_YAML.resolve()}")
if not INITIAL_CHECKPOINT.is_file():
    raise FileNotFoundError(f"Initialization checkpoint not found: {INITIAL_CHECKPOINT}")

model = YOLO(str(INITIAL_CHECKPOINT))
model.train(
    data=str(DATA_YAML),
    epochs=50,
    imgsz=640,
    batch=8,
    device=0,
    workers=2,
    patience=12,
    amp=True,
    pretrained=True,
    project=str(PROJECT),
    name="SCORPIOUSv1_GPU_50E",
    exist_ok=True,
    save=True,
    plots=True,
    verbose=True,
)
