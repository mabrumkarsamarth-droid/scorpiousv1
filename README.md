# SCORPIOUSv1

SCORPIOUSv1 is a five-class object-detection model for identifying visible material categories in images.

## Scope

The model's labels are **plastic**, **glass**, **metal**, **paper_cardboard**, and **foam**. It predicts these visual material categories only. It does **not** determine compostability, biodegradability, wet/dry status, contamination, recyclability, or disposal safety. A material prediction must not be treated as a waste-disposal instruction.

## Files

- `models/scorpiousv1.pt` — selected GPU-trained PyTorch checkpoint (`SCORPIOUSv1_GPU_best.pt`).
- `models/scorpiousv1.onnx` — supplied ONNX export of the GPU best checkpoint. PyTorch/ONNX numerical and detection parity has not yet been established; validate before deployment.
- `models/checkpoints/SCORPIOUSv1_GPU_last.pt` — supplied last checkpoint.
- `models/checkpoints/SCORPIOUSv1_CPU_TEST_best.pt` — initialization/development checkpoint. It is not the selected final GPU checkpoint.
- `configuration/category_mapping.json` — candidate TACO-to-five-class mapping extracted from the project notebook.
- `inference/` — minimal inspection and prediction scripts.
- `training/train.py` — recorded fine-tuning settings; dataset files are not included.

## Class IDs

| ID | Class |
|---:|---|
| 0 | plastic |
| 1 | glass |
| 2 | metal |
| 3 | paper_cardboard |
| 4 | foam |

## Quick start (Windows PowerShell)

From the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python inference\inspect_model.py
python inference\predict.py "path\to\image.jpg" --save
```

For a single image using the ONNX export, specify `--model models/scorpiousv1.onnx`. ONNX inference is supplied but has not yet been parity-validated against the PyTorch checkpoint.

## Training record

The notebook's GPU training cell records:

- Architecture family: YOLO11n
- Initialization checkpoint: `SCORPIOUSv1_CPU_TEST_best.pt`
- Runtime: Ultralytics 8.4.234, Python 3.13.16, PyTorch 2.11.0+cu130
- GPU: NVIDIA Tesla T4
- Epochs configured: 50
- Image size: 640
- Batch size: 8
- Device: GPU 0
- Workers: 2
- Early-stopping patience: 12
- AMP: enabled
- Training output name: `SCORPIOUSv1_GPU_50E`

The run was reported as stopping at epoch 49/50, with best epoch 37. The reported validation metrics associated in the project notes with this run are precision 0.283, recall 0.268, mAP50 0.239, and mAP50-95 0.191. These are **validation** metrics, not held-out test metrics. The independent test split has not been verified in this release package.

## Dataset and attribution

The prepared dataset is derived from **TACO (Trash Annotations in Context)** by Pedro F. Proença and Pedro Simões. The project records 1,500 images split into 1,200 train, 150 validation, and 150 test images, with 3,321 selected annotations. The original TACO annotation source records 1,500 images, 4,784 annotations, and 60 categories. This repository does not include TACO images or the complete TACO dataset. Obtain the dataset from its original source and review its terms before use or redistribution:

- TACO project: https://github.com/pedropro/TACO
- TACO dataset record: https://zenodo.org/records/3354286

The class mapping in `configuration/category_mapping.json` is the candidate mapping extracted from the notebook. Dataset audit outputs have inconsistent class-count snapshots across stages; therefore this README does not claim a fully reconciled annotation audit.

## Validation status and limitations

This package contains the uploaded checkpoint files and their SHA-256 checksums. In the packaging environment, the checkpoint files could not be loaded through Ultralytics because Ultralytics is not installed. The ONNX file was not parsed or executed because ONNX Runtime is not installed. Consequently, the following remain unverified here:

1. Runtime loading of the PyTorch checkpoint and actual embedded class names.
2. ONNX graph validity and inference execution.
3. PyTorch-versus-ONNX output parity.
4. Independent held-out test metrics.
5. The discrepancy between earlier audit notes of seven and nine corrected boxes.

Do not describe the model as production-ready or deployment-validated until these checks are completed.

## Licensing status

No license file is included intentionally. The model was trained with Ultralytics YOLO11/Ultralytics tooling, and the applicable Ultralytics licensing obligations must be reviewed before public redistribution. The TACO source dataset also has its own terms. Do not assume that one repository license overrides upstream model, code, or dataset terms. See `documentation/LICENSE_REVIEW_REQUIRED.md` before publishing.

## Hardware scope

This release is AI-only. Arduino, Bluetooth, camera-hardware control, Rust, and waste-sorting mechanism code are intentionally excluded.
