# GitHub upload notes

This folder is the extracted release candidate plus an activity log and local validation report.

Before uploading:
1. Review `README.md`, `RELEASE_STATUS.json`, and `configuration/category_mapping.json`.
2. Do not claim production readiness or verified real-world accuracy.
3. The breadboard image in `validation/evidence/` is a non-waste test input, not a positive waste example.
4. If available on the Windows PC, copy `pytorch_result.jpg` and `onnx_result.jpg` from `C:\SCORPIOUSv1_VALIDATION_RESULTS\` into `validation/evidence/`.
5. Reconcile the dataset correction count (7 vs 9), candidate category mapping, and conflicting metric records.
6. Resolve Ultralytics and TACO licensing before making the repository public.

The dataset archive is not included. Do not upload the 5 GB dataset to this GitHub repository through the browser.
