# SCORPIOUSv1 Model Card

## Model

- Name: SCORPIOUSv1
- Task: object detection
- Architecture family recorded in training notebook: YOLO11n
- Output classes: plastic, glass, metal, paper_cardboard, foam
- Input size used in recorded training: 640
- Primary supplied artifact: `models/scorpiousv1.pt`
- Supplied export: `models/scorpiousv1.onnx`

## Intended use

Research, education, and experimentation on visual detection of the five listed material categories.

## Out-of-scope use

The model does not assess compostability, biodegradability, wet/dry state, contamination, food safety, recyclability, or disposal suitability. Do not use it as the sole basis for automated waste routing or safety-critical decisions.

## Training data

A curated five-class subset derived from TACO. Project records: 1,500 images (1,200 train, 150 validation, 150 test) and 3,321 selected annotations. TACO is the upstream source; the project does not claim ownership of its images. The dataset is not redistributed in this model package.

## Recorded validation results

Precision 0.283; recall 0.268; mAP50 0.239; mAP50-95 0.191. These are recorded validation values associated with the GPU training run in project notes, not independent test results. Metrics should be reproduced from the exact checkpoint and dataset before being relied upon.

## Known limitations

- Class imbalance: foam and glass have substantially fewer examples than plastic.
- The source imagery is litter-focused and may not represent all waste collection environments.
- Material appearance can be ambiguous (labels, coatings, mixed materials, dirt, lighting, occlusion).
- No verified independent test result is included here.
- ONNX parity has not been established.
- Embedded class metadata and runtime loading have not been checked in this environment.

## Ethical and operational considerations

Predictions can be wrong. Provide human review for consequential decisions. Do not infer material composition or disposal suitability from appearance alone.
