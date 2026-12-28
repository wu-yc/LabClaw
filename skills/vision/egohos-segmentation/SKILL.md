---
name: egohos-segmentation
description: Segment hands and the objects they touch in egocentric images and videos with EgoHOS (ECCV 2022). Gives pixel masks for the left hand, right hand, contact boundary and interacting objects. Use when boxes from handtracking are not precise enough. Needs Linux and an NVIDIA GPU.
license: MIT
metadata:
    skill-author: LabClaw / LabOS Contributors
    original-repo: https://github.com/owenzlz/EgoHOS
    skill-category: Computer Vision
---

# EgoHOS hand-object segmentation

[owenzlz/EgoHOS](https://github.com/owenzlz/EgoHOS) runs three segmentation models in turn: both hands, then the contact boundary, then the objects in contact. It is used through shell scripts in its `mmsegmentation` folder. There is no `egohos` Python package.

Requirements: Linux, Python 3, NVIDIA GPU with CUDA.

## Setup

```bash
git clone https://github.com/owenzlz/EgoHOS
cd EgoHOS
pip install -r requirements.txt
pip install -U openmim
mim install mmcv-full==1.6.0
cd mmsegmentation && pip install -v -e . && cd ..
bash download_checkpoints.sh
```

`mmcv-full` 1.6.0 has to match your PyTorch and CUDA versions. If the build fails, choose a matching pair from the [MMCV installation page](https://mmcv.readthedocs.io/en/v1.6.0/get_started/installation.html) in a new environment.

If `mmsegmentation/work_dirs` is missing after the download, Google Drive refused the scripted download: open the link in `download_checkpoints.sh` in a browser and unzip the file in `mmsegmentation`.

## Images

Put your images in `testimages/images`, then:

```bash
cd mmsegmentation
bash pred_all_obj1.sh    # hands, contact boundary, objects touched directly
bash pred_all_obj2.sh    # also objects touched through another object
```

Masks go to `testimages/pred_twohands`, `testimages/pred_cb` and `testimages/pred_obj1`. Folders ending in `_vis` hold overlays to look at. Run the steps in this order, because each model reads the masks of the one before it.

## Videos

```bash
cd mmsegmentation
python predict_video.py \
    --mode obj1 \
    --input_video_file ../clip.mp4 \
    --output_video_file ../clip_segmented.mp4
```

`--mode obj2` adds objects touched through another object. Leave `--remove_intermediate_images` out to keep the masks of each frame.

## Label values

The dataset uses these values:

| Value | Meaning |
|------:|---------|
| 0 | background |
| 1 | left hand |
| 2 | right hand |
| 3, 4, 5 | object touched by the left hand, right hand, both hands |
| 6, 7, 8 | object touched through another object: left, right, both |

Each prediction step writes its own mask, so object masks can use a smaller set of values than this table. Print `numpy.unique(mask)` and compare it with the overlay before you count pixels.

## Measure

```python
import cv2
import numpy as np

hands = cv2.imread("testimages/pred_twohands/frame.png", cv2.IMREAD_UNCHANGED)
print(np.unique(hands), "left:", (hands == 1).sum(), "right:", (hands == 2).sum(), "pixels")
```

- Predictions are per frame, so masks can flicker. Smooth measurements over time.
- Check gloved hands and transparent labware on your own footage first: both are hard cases.

Cite: Zhang et al., *Fine-Grained Egocentric Hand-Object Segmentation: Dataset, Model, and Applications*, ECCV 2022.
