#!/usr/bin/env python3
"""Detect hands in an image or video with the victordibia/handtracking SSD model.

Runs the repository's TensorFlow 1 frozen graph on current TensorFlow 2.

    python detect_hands.py --graph handtracking/hand_inference_graph/frozen_inference_graph.pb \
        --input clip.mp4 --json hands.json --annotated clip_hands.mp4
"""
import argparse
import json
from pathlib import Path

import cv2
import tensorflow as tf

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}


class HandDetector:
    def __init__(self, graph_path):
        graph_def = tf.compat.v1.GraphDef()
        graph_def.ParseFromString(Path(graph_path).read_bytes())
        graph = tf.Graph()
        with graph.as_default():
            tf.import_graph_def(graph_def, name="")
        self.session = tf.compat.v1.Session(graph=graph)

    def __call__(self, bgr, threshold):
        """Return [{"score", "box": [left, top, right, bottom]}] in pixels, best first."""
        height, width = bgr.shape[:2]
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        boxes, scores = self.session.run(
            ["detection_boxes:0", "detection_scores:0"], {"image_tensor:0": rgb[None]}
        )
        return [
            {
                "score": round(float(score), 4),
                "box": [int(left * width), int(top * height), int(right * width), int(bottom * height)],
            }
            for (top, left, bottom, right), score in zip(boxes[0], scores[0])
            if score >= threshold
        ]


def draw(bgr, hands):
    for hand in hands:
        left, top, right, bottom = hand["box"]
        cv2.rectangle(bgr, (left, top), (right, bottom), (77, 255, 9), 2)
        cv2.putText(bgr, f"{hand['score']:.2f}", (left, max(top - 5, 12)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (77, 255, 9), 1)
    return bgr


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--graph", required=True, help="path to frozen_inference_graph.pb")
    parser.add_argument("--input", required=True, help="image or video file")
    parser.add_argument("--threshold", type=float, default=0.5, help="minimum score to keep a box (default 0.5)")
    parser.add_argument("--json", help="write the detections of every frame here")
    parser.add_argument("--annotated", help="write an image or .mp4 with the boxes drawn")
    args = parser.parse_args()

    detector = HandDetector(args.graph)
    frames = []
    if Path(args.input).suffix.lower() in IMAGE_SUFFIXES:
        image = cv2.imread(args.input)
        if image is None:
            parser.error(f"cannot read {args.input}")
        hands = detector(image, args.threshold)
        frames.append({"frame": 0, "time_s": 0.0, "hands": hands})
        if args.annotated:
            cv2.imwrite(args.annotated, draw(image, hands))
    else:
        video = cv2.VideoCapture(args.input)
        if not video.isOpened():
            parser.error(f"cannot read {args.input}")
        fps = video.get(cv2.CAP_PROP_FPS) or 30.0
        writer = None
        while True:
            ok, frame = video.read()
            if not ok:
                break
            hands = detector(frame, args.threshold)
            frames.append({"frame": len(frames), "time_s": round(len(frames) / fps, 3), "hands": hands})
            if args.annotated:
                if writer is None:
                    size = (frame.shape[1], frame.shape[0])
                    writer = cv2.VideoWriter(args.annotated, cv2.VideoWriter_fourcc(*"mp4v"), fps, size)
                writer.write(draw(frame, hands))
        video.release()
        if writer:
            writer.release()

    if args.json:
        Path(args.json).write_text(json.dumps(frames, indent=2))
    seen = sum(bool(frame["hands"]) for frame in frames)
    print(f"{len(frames)} frame(s), hands found in {seen}")


if __name__ == "__main__":
    main()
