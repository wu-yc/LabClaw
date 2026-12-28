---
name: handtracking
description: Detect hands in egocentric images and videos with the victordibia/handtracking SSD-MobileNet model trained on EgoHands. Returns a bounding box and score per hand and can write an annotated video. Runs on CPU. Use for fast hand localization; use hands-3d-pose for joints or egohos-segmentation for masks.
license: MIT
metadata:
    skill-author: LabClaw / LabOS Contributors
    original-repo: https://github.com/victordibia/handtracking
    skill-category: Computer Vision
---

# Hand detection in egocentric video

[victordibia/handtracking](https://github.com/victordibia/handtracking) is an SSD-MobileNet detector trained on the EgoHands dataset (first-person views of people using their hands on a table). It has one class, `hand`: it does not tell left from right and gives no joints or masks.

The repository's own scripts were written for TensorFlow 1.4 and do not run on TensorFlow 2. Use the script bundled with this skill, which loads the same trained model on current TensorFlow.

## Setup

```bash
git clone --depth 1 https://github.com/victordibia/handtracking.git
pip install tensorflow opencv-python
```

The trained model comes with the clone: `handtracking/hand_inference_graph/frozen_inference_graph.pb`.

## Run

`scripts/detect_hands.py` is in the same folder as this file.

```bash
python scripts/detect_hands.py \
    --graph handtracking/hand_inference_graph/frozen_inference_graph.pb \
    --input clip.mp4 \
    --json hands.json \
    --annotated clip_hands.mp4
```

| Option | Meaning |
|--------|---------|
| `--input` | An image or a video file |
| `--threshold` | Minimum score to keep a box, 0.5 by default |
| `--json` | Detections of every frame |
| `--annotated` | Copy of the image, or an `.mp4`, with the boxes drawn |

The JSON holds one entry per frame. Boxes are in pixels, as `[left, top, right, bottom]`:

```json
[{"frame": 0, "time_s": 0.0, "hands": [{"score": 0.9681, "box": [298, 336, 420, 467]}]}]
```

## Use from Python

```python
import cv2
from detect_hands import HandDetector  # run from the scripts folder

detector = HandDetector("handtracking/hand_inference_graph/frozen_inference_graph.pb")
hands = detector(cv2.imread("frame.jpg"), threshold=0.5)
```

## Check the result

- Watch a few seconds of the annotated video before you use the numbers.
- Lower `--threshold` when hands are missed, raise it when other objects are boxed. Report the threshold you used.
- The model was trained on bare hands seen from a head-mounted camera. Gloves, unusual backgrounds and third-person views can lower its accuracy, so check it on gloved lab footage first.
- Detections are per frame. To follow one hand over time, match boxes between frames, for example by overlap.
- For live use, shrink frames to about 320x240 first: the author reports 21 FPS at that size on a 2017 laptop CPU.
- To run in a browser instead, use the same author's [Handtrack.js](https://github.com/victordibia/handtrack.js/).
