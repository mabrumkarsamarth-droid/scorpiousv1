# SCORPIOUSv1 Local Validation Report
Date: 13 December 2026

## Model loading and class inspection
The local inspection script loaded `models/scorpiousv1.pt` and reported:
0 plastic; 1 glass; 2 metal; 3 paper_cardboard; 4 foam.

The user ran SHA-256 checks on both model files. The visible PowerShell output was truncated, but its displayed prefixes matched the expected hashes recorded in `checksums/SHA256SUMS.txt`:
- PT: `19a128aa0cde7978778ae0b4eaacf4f5cb0326e8512e88eb0523e376f785d1d0`
- ONNX: `79780f4df4e0e17cf08de03687dcf6e6ffdc933fe9923183dd250a28d7b76890`

## Single-image PT/ONNX comparison
Settings: imgsz=640, conf=0.25, iou=0.7, CPU.

Input image was an electronics breadboard photograph, not a waste photograph.

| Class | PT confidence | ONNX confidence | Box IoU |
|---|---:|---:|---:|
| metal | 0.7930 | 0.8464 | 0.960 |
| paper_cardboard | 0.4873 | 0.4690 | 0.991 |
| paper_cardboard | 0.3753 | 0.4796 | 0.823 |

PyTorch returned 3 detections; ONNX returned 4. Three same-class detections matched at IoU >= 0.50. ONNX produced one additional paper_cardboard detection (confidence 0.2556).

## Interpretation
Checkpoint loading, ONNX Runtime loading and inference execution passed. PT/ONNX consistency is a partial pass. This single non-waste photograph cannot establish waste classification accuracy; predictions on it must not be described as successful waste recognition.

The comparison script reported saving annotated files to the user's Windows path:
`C:\SCORPIOUSv1_VALIDATION_RESULTS\pytorch_result.jpg`
`C:\SCORPIOUSv1_VALIDATION_RESULTS\onnx_result.jpg`

Those two annotated output files were not present in the supplied release ZIP and are not included here. Copy them into `validation/evidence/` after reviewing them if they are available locally.
