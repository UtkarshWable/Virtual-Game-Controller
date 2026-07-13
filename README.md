# Virtual Game Controller

## Overview
This project is a Virtual Game Controller built using Python, OpenCV, and MediaPipe. It uses a webcam to detect hand gestures and converts them into keyboard and mouse actions for controlling computer games.

## Features
- Real-time hand tracking
- Gesture recognition
- Move Left (A)
- Move Right (D)
- Move Forward (W)
- Jump (Space)
- Shoot (Mouse Click)
- Reload (R)
- Sprint (Shift)
- Stop Gesture
- FPS Counter

## Technologies Used
- Python
- OpenCV
- MediaPipe
- PyAutoGUI
- Pynput

## Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/Virtual-Game-Controller.git
```

2. Open the project folder.

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the project:

```bash
python main.py
```

## Controls

| Gesture | Action |
|---------|--------|
| Index Left | A (Move Left) |
| Index Right | D (Move Right) |
| Index Up | W (Move Forward) |
| Thumb Up | Space (Jump) |
| Two Fingers | Shoot |
| Three Fingers | Reload |
| Open Palm | Sprint |
| Fist | Stop |

## Project Structure

Virtual-Game-Controller/
- main.py
- README.md
- requirements.txt
- .gitignore
- venv/

## Future Improvements
- Better gesture recognition
- Custom gesture mapping
- Multiple hand support
- Support for more games

## Author

Utkarsh sanjay Wable