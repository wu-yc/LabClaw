---
name: hot3d
description: Download, view and read HOT3D, Meta's egocentric dataset with ground-truth 3D poses of hands and objects recorded on Aria glasses and Quest 3. Use to train or test hand and object tracking models. It is a dataset with an API, not a tracker for your own videos.
license: Apache-2.0 for the toolkit; the dataset has its own licence agreement
metadata:
    skill-author: LabClaw / LabOS Contributors
    original-repo: https://github.com/facebookresearch/hot3d
    skill-category: Computer Vision / XR
---

# HOT3D dataset toolkit

[facebookresearch/hot3d](https://github.com/facebookresearch/hot3d) gives access to recordings from Aria glasses and Quest 3 with ground-truth poses of hands, objects and the headset. It holds no pretrained tracker: to track hands in your own footage use `handtracking`, `egohos-segmentation` or `hands-3d-pose`.

Choose a version:

| Version | Use it for |
|---------|------------|
| Full HOT3D, VRS format | Whole recordings, the viewer and the Python API |
| [HOT3D-Clips](https://huggingface.co/datasets/bop-benchmark/hot3d), WebDataset format | Training and benchmarks: 3,832 clips of 150 frames each |

## Setup

```bash
git clone https://github.com/facebookresearch/hot3d.git
cd hot3d/hot3d
conda create --name hot3d python=3.10
conda activate hot3d
python3 -m pip install projectaria_tools==1.5.1 torch requests rerun-sdk==0.16.0 vrs matplotlib
```

Hand meshes also need `smplx` and `chumpy`, which have their own licences:

```bash
python3 -m pip install 'git+https://github.com/vchoutas/smplx.git' 'git+https://github.com/mattloper/chumpy'
```

## Download the full dataset

The user accepts the [HOT3D licence](https://www.projectaria.com/datasets/hot3d/license/) and signs up on the [HOT3D page](https://www.projectaria.com/datasets/hot3D/), which gives JSON files with links that work for 14 days. Then, from the `hot3d` folder used above:

```bash
cd data_downloader
mkdir -p ../dataset
python3 dataset_downloader_base_main.py -c Hot3DAssets_download_urls.json -o ../dataset --sequence_name all
python3 dataset_downloader_base_main.py -c Hot3DAria_download_urls.json -o ../dataset --sequence_name P0003_c701bd11 --data_types all
cd ..
```

Start with one sequence. `--sequence_name all` downloads everything in the JSON file.

## View a sequence

```bash
python3 viewer.py --sequence_folder dataset/P0003_c701bd11 --object_library_folder dataset/assets --hand_type UMETRACK
```

For MANO hands, add `--mano_model_folder <folder with MANO_LEFT.pkl and MANO_RIGHT.pkl> --hand_type MANO`. The user gets those files from [mano.is.tue.mpg.de](https://mano.is.tue.mpg.de/) after accepting its licence.

## Read it from Python

`HOT3D_Tutorial.ipynb` in the same folder shows how to create a `Hot3dDataProvider` for a sequence. The provider then offers:

| Property or method | Content |
|--------------------|---------|
| `device_data_provider` | Images and camera calibration |
| `umetrack_hand_data_provider`, `mano_hand_data_provider` | Hand poses |
| `object_pose_data_provider`, `object_library` | Object poses and models |
| `device_pose_data_provider` | Headset poses |
| `hand_box2d_data_provider`, `object_box2d_data_provider` | 2D boxes and visibility |
| `get_sequence_metadata()` | Participant, device and whether ground truth is available |

Each sequence has CSV masks that mark usable frames, such as `mask_hand_visible.csv` and `mask_qa_pass.csv`. Combine them with `combine_mask_data` from `data_loaders.loader_masks` before you compute statistics.

## Avoid these mistakes

- Participants P0004, P0005, P0006, P0008, P0016 and P0020 are the test set and have no public ground truth.
- Split by participant, not by frame, or the same person ends up in training and test data.

Cite the [HOT3D paper](https://arxiv.org/pdf/2411.19167).
