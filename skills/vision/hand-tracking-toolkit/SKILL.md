---
name: hand-tracking-toolkit
description: Load UmeTrack and HOT3D hand tracking data, draw hand keypoints and meshes, and score predictions with Meta's hand_tracking_toolkit. Computes the metrics of the Multiview Egocentric Hand Tracking Challenge (MPJPE, PCK-AUC). Use to benchmark a hand tracker, not to run one.
license: Apache-2.0
metadata:
    skill-author: LabClaw / LabOS Contributors
    original-repo: https://github.com/facebookresearch/hand_tracking_toolkit
    skill-category: Computer Vision / Evaluation
---

# Hand tracking evaluation toolkit

[facebookresearch/hand_tracking_toolkit](https://github.com/facebookresearch/hand_tracking_toolkit) loads two datasets, draws hands and computes challenge metrics. It does not predict poses.

## Setup

```bash
git clone https://github.com/facebookresearch/hand_tracking_toolkit.git
cd hand_tracking_toolkit
pip install .
pip install git+https://github.com/vchoutas/smplx.git git+https://github.com/mattloper/chumpy
```

`smplx`, `chumpy` and the MANO files have their own licences. The user downloads `MANO_LEFT.pkl` and `MANO_RIGHT.pkl` from [mano.is.tue.mpg.de](https://mano.is.tue.mpg.de/) after accepting its licence.

Data, both on Hugging Face as one tar file per sequence: [UmeTrack](https://huggingface.co/datasets/facebook/hand_tracking_challenge_umetrack/tree/main) and [HOT3D-Clips](https://huggingface.co/datasets/bop-benchmark/hot3d).

## Load and draw hand crops

```python
import cv2
from hand_tracking_toolkit.dataset import build_hand_dataset
from hand_tracking_toolkit.hand_models.mano_hand_model import MANOHandModel
from hand_tracking_toolkit.visualization import visualize_hand_crop_data

mano = MANOHandModel("/path/to/mano/folder")
dataset = build_hand_dataset(
    "/path/to/dataset/root",
    ["sequence0000"],
    load_monochrome=True,
    load_rgb=True,
    output_crops=True,
    crop_size=128,
)
for i, sample in enumerate(dataset):
    image = visualize_hand_crop_data(
        sample, mano, visualize_mesh=True, visualize_keypoints=True, pose_type="umetrack"
    )
    cv2.imwrite(f"crop_{i:05d}.png", image)
    if i == 20:
        break
```

Prefer the UmeTrack annotations for training: the MANO ones were fitted to them and are slightly less accurate.

## Score predictions

Pose predictions are a JSON list with one entry per hand per frame:

```json
[{"sequence_name": "sequence0000", "frame_id": 0, "pose": [], "wrist_xform": [], "hand_side": 0}]
```

`pose` holds the MANO pose parameters and `hand_side` is 0 for left and 1 for right. `hand_tracking_toolkit/submissions.py` has functions that write this file. For UmeTrack include every frame, for HOT3D every 10th frame (0, 10, 20, ...).

There is no public validation set, so hold out some training sequences as one:

```bash
python3 scripts/write_annotations_files.py --input-dir /path/to/heldout/umetrack --output-dir gt
cd gt
for f in *.json; do mv "$f" "${f%.*}_umetrack.json"; done
tar -czf gt.tar.gz gt*.json /path/to/mano/folder
cd ..

tar -czf pose_submission.tar.gz result_pose_umetrack.json
python3 scripts/run_evaluation.py \
    --test-annotation-file gt/gt.tar.gz \
    --user-submission-file pose_submission.tar.gz \
    --phase-codename pose_estimation
```

Use `--phase-codename shape_estimation` with `result_shape_umetrack.json` for hand shape. The metric functions, such as `compute_mpjpe` and `compute_pck_auc`, are in `hand_tracking_toolkit/metrics.py`.

When you report a score, give the dataset, the held-out sequences, the number of frames and whether hand shape was given or estimated.
