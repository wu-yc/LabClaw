---
name: hands-3d-pose
description: Estimate 3D hand pose and mesh from single egocentric images with WildHands (ECCV 2024) or HaMeR, using the demo branch of ap229997/hands. Writes images with the hand mesh drawn over the input. Use when you need hand shape and joints rather than boxes. Needs an NVIDIA GPU and the MANO hand model.
license: See the original repository, which states no licence; MANO has its own licence
metadata:
    skill-author: LabClaw / LabOS Contributors
    original-repo: https://github.com/ap229997/hands
    skill-category: Computer Vision
---

# 3D hand pose from egocentric images

The `demo` branch of [ap229997/hands](https://github.com/ap229997/hands/tree/demo) runs two models on a folder of images: WildHands, trained on egocentric data, and HaMeR, a general hand model. It works on images, not videos, and is used through `demo.py`.

Requirements: Linux, NVIDIA GPU with CUDA, conda.

## Setup

```bash
git clone -b demo --single-branch --recursive https://github.com/ap229997/hands.git
cd hands
conda create --name demo python=3.10
conda activate demo
conda install pytorch=1.13.1 torchvision=0.14.1 pytorch-cuda=11.7 -c pytorch -c nvidia
conda install -c fvcore -c iopath -c conda-forge fvcore iopath
conda install -c bottler nvidiacub
conda install pytorch3d -c pytorch3d
pip install -e .[all]
pip install -v -e third-party/ViTPose
pip install easydict gdown
bash fetch_models.sh
```

Two downloads are manual:

1. **ViTPose:** get `wholebody.pth` from the link in the demo branch README and put it in `downloads/_DATA/vitpose_ckpts/vitpose+_huge/`.
2. **MANO:** the user registers at [mano.is.tue.mpg.de](https://mano.is.tue.mpg.de) and accepts its licence. Put `MANO_RIGHT.pkl` in `downloads/_DATA/data/mano` for HaMeR, and both `MANO_RIGHT.pkl` and `MANO_LEFT.pkl` in `downloads/wildhands` for WildHands.

```bash
export CACHE_DIR_HAMER=downloads/_DATA
export HAMER_MANO_DIR=downloads/_DATA/data
export WILDHANDS_MANO_DIR=downloads/wildhands
export INTRX_PATH=downloads/wildhands/intrx.pkl
```

## Run

For a video, extract frames first:

```bash
mkdir -p frames
ffmpeg -i clip.mp4 -vf fps=5 frames/%06d.jpg
```

WildHands, for head-mounted cameras:

```bash
python demo.py --img_folder frames --out_folder out --focal_length 1000 \
    --wildhands_ckpt downloads/wildhands/wildhands.ckpt
```

HaMeR, for other views:

```bash
python demo.py --img_folder frames --out_folder out \
    --hamer_ckpt downloads/_DATA/hamer_ckpts/checkpoints/hamer.ckpt
```

Set `--focal_length` to your camera's focal length in pixels. The default of 1000 suits the example images only, and a wrong value makes the 3D distances wrong. `--body_detector regnety` uses less GPU memory.

## Output

`out/` holds one image per input, with the predicted hand mesh drawn on it. The demo does not save joint coordinates. To get them, edit `demo.py` to save the model output with `numpy.savez` before the drawing step.

## Check the result

- Hands are found from ViTPose keypoints. When those are wrong the hand crop is wrong too, and the demo does not detect this, so look at the overlays.
- Each frame is predicted on its own. Smooth over time before you compute speeds or angles.

Cite: Prakash et al., *3D Hand Pose Estimation in Everyday Egocentric Images*, ECCV 2024, and Pavlakos et al., *Reconstructing Hands in 3D with Transformers*, CVPR 2024.
