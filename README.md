# Human Pose Estimation

A real-time human pose estimation project built with Python, OpenCV, and MediaPipe. It detects human body landmarks from images and video streams and demonstrates how pose landmarks can be used for simple fitness activity tracking.

## Project Overview

This repository contains several pose-estimation examples, from basic landmark detection to a biceps-curl counter.

### Features

- Detect and visualize human body landmarks using MediaPipe Pose.
- Process video frames with OpenCV.
- Calculate angles between selected body landmarks.
- Display pose landmarks and frame-rate information.
- Demonstrate a biceps-curl repetition counter using arm-angle measurements.

## Technology Stack

- **Python**
- **OpenCV** – image and video processing.
- **MediaPipe** – human pose landmark detection.
- **NumPy** – numerical operations used by the exercise-tracking example.

## Project Structure

```text
.
├── AiTrainer/
│   ├── 1.jpg
│   └── sample videos
├── PoseVideos/
│   └── sample videos
├── AiTrainerproject.py
├── OurAwesomePoseProject.py
├── PoseEstimationMin.py
└── PoseEstimationModule.py
```

## Main Scripts

| File | Description |
|---|---|
| `PoseEstimationMin.py` | A minimal example of pose landmark detection and visualization. |
| `OurAwesomePoseProject.py` | Demonstrates accessing and displaying a specific body landmark while processing video. |
| `PoseEstimationModule.py` | Reusable `PoseDetector` class for detecting poses, retrieving landmark positions, and calculating angles. |
| `AiTrainerproject.py` | Demonstrates a biceps-curl counter based on arm-angle measurements. |

## Setup

Use Python in a virtual environment, then install the required libraries:

```bash
pip install opencv-python mediapipe numpy
```

## Run

Run a script from the repository root:

```bash
python PoseEstimationMin.py
```

Other examples can be started in the same way:

```bash
python OurAwesomePoseProject.py
python AiTrainerproject.py
```

The example scripts use local video paths. Make sure the referenced media files are available in the expected folders before running them.

## How It Works

1. OpenCV reads frames from a video source.
2. MediaPipe Pose detects body landmarks in each frame.
3. The project uses landmark coordinates to visualize body position and calculate angles.
4. The trainer example maps the arm angle to a progress value and counts repetitions based on movement direction.

## Notes

- This repository is an educational computer-vision project and a demonstration of pose-based activity tracking.
- The biceps-curl counter uses fixed angle thresholds; results may vary with camera placement and individual movement.
- This README documents the current project structure and behavior. The source code has not been changed as part of this documentation work.
