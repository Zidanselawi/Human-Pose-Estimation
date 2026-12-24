# Real-Time Human Pose Estimation & Fitness Tracking

A real-time human pose estimation project built with **Python**, **OpenCV**, and **MediaPipe**. The project detects and visualizes human body landmarks in video frames, calculates joint angles, and demonstrates pose-based fitness activity tracking through a biceps-curl repetition counter.

## Features

- Detect and visualize human body landmarks using MediaPipe Pose.
- Process video frames with OpenCV.
- Retrieve body landmark coordinates.
- Calculate angles between selected body landmarks.
- Display pose landmarks and frame-rate information.
- Track biceps-curl repetitions using arm-angle measurements.
- Organize pose detection functionality in a reusable \`PoseDetector\` class.

## Technology Stack

- **Python** – application language
- **OpenCV** – image and video processing
- **MediaPipe Pose** – human body landmark detection
- **NumPy** – numerical operations for exercise tracking

## Project Structure

\`\`\`text
.
├── AiTrainer/
│   ├── 1.jpg
│   ├── 2.mp4
│   ├── 3.mp4
│   ├── 4.mp4
│   ├── 5.mp4
│   └── 6.mp4
├── PoseVideos/
│   ├── 1.mp4
│   ├── 2.mp4
│   ├── 3.mp4
│   └── 4.mp4
├── AiTrainerproject.py
├── OurAwesomePoseProject.py
├── PoseEstimationMin.py
├── PoseEstimationModule.py
├── requirements.txt
└── README.md
\`\`\`

## Main Scripts

| File | Description |
|---|---|
| \`PoseEstimationMin.py\` | Basic pose landmark detection and visualization using MediaPipe Pose. |
| \`OurAwesomePoseProject.py\` | Uses the \`PoseDetector\` module to retrieve and display a selected body landmark. |
| \`PoseEstimationModule.py\` | Contains the reusable \`PoseDetector\` class for pose detection, landmark position retrieval, and angle calculation. |
| \`AiTrainerproject.py\` | Implements a biceps-curl repetition counter based on arm-angle measurements. |

## Getting Started

### 1. Install Git LFS

The sample MP4 videos are tracked with Git LFS. Install Git LFS and initialize it before cloning the repository.

\`\`\`bash
git lfs install
\`\`\`

### 2. Clone the repository

\`\`\`bash
git clone https://github.com/Zidanselawi/Human-Pose-Estimation.git
cd Human-Pose-Estimation
\`\`\`

### 3. Create a virtual environment

**Windows (PowerShell):**

\`\`\`powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
\`\`\`

**macOS / Linux:**

\`\`\`bash
python3 -m venv .venv
source .venv/bin/activate
\`\`\`

### 4. Install dependencies

\`\`\`bash
python -m pip install --upgrade pip
pip install -r requirements.txt
\`\`\`

## Run the Examples

Run the scripts from the repository root:

**Basic pose estimation:**

\`\`\`bash
python PoseEstimationMin.py
\`\`\`

**Pose detection with the reusable module:**

\`\`\`bash
python OurAwesomePoseProject.py
\`\`\`

**Biceps-curl repetition counter:**

\`\`\`bash
python AiTrainerproject.py
\`\`\`

The examples read their sample videos from the \`PoseVideos/\` and \`AiTrainer/\` directories.

## How It Works

1. OpenCV reads video frames.
2. MediaPipe Pose processes each frame and detects body landmarks.
3. Landmark coordinates are used to visualize body position and calculate joint angles.
4. The fitness-tracking example maps the arm angle to a progress value and counts repetitions based on movement direction.

## Author

**Zidan Selawi**

- GitHub: [@Zidanselawi](https://github.com/Zidanselawi)
