# SCORPIOUSv1 Development Activity Log
Record date: 13 December 2026

## Dataset preparation
- Source: TACO (Trash Annotations in Context).
- Prepared snapshot: 1,500 images (1,200 train, 150 validation, 150 test).
- Selected annotations: 3,321.
- Recorded counts: plastic 2,028; glass 254; metal 544; paper_cardboard 355; foam 140.
- 152 EXIF orientation corrections were reported.
- Audit discrepancy remains: box corrections recorded as 7 in one record and 9 in another.
- Category mapping remains marked as a candidate/unapproved mapping in the notebook record.

## GPU training
- Architecture: YOLO11n; initialization checkpoint: SCORPIOUSv1_CPU_TEST_best.pt.
- Ultralytics 8.4.234; Python 3.13.16; PyTorch 2.11.0+cu130.
- GPU: NVIDIA Tesla T4.
- Configured epochs 50; image size 640; batch size 8; workers 2; patience 12; AMP enabled.
- Best epoch recorded as 37; run stopped at epoch 49/50.
- Recorded validation metrics: precision 0.283, recall 0.268, mAP50 0.239, mAP50-95 0.191.
- These are validation metrics, not verified held-out test metrics. A separate earlier output has conflicting values and must be reconciled against original logs.

## Local model checks
- Windows virtual environment used.
- PyTorch checkpoint loaded successfully.
- Reported class names: plastic, glass, metal, paper_cardboard, foam.
- ONNX Runtime loaded the ONNX export with CPUExecutionProvider.
- Both models ran on the same image.
- PyTorch detections: 3; ONNX detections: 4.
- Three same-class matches at IoU >= 0.50:
  - metal: IoU 0.960
  - paper_cardboard: IoU 0.991
  - paper_cardboard: IoU 0.823
- ONNX returned one additional paper_cardboard detection.

## Open issues
- Box correction discrepancy (7 vs 9).
- Candidate category mapping approval.
- Conflicting metric records.
- Independent test-set metrics not verified.
- Representative waste-image validation still required.
- Ultralytics and TACO licensing review required before public release.
