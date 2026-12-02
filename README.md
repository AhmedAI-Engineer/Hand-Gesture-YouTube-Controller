# Hand Gesture YouTube Controller

A real-time touchless media controller built with **OpenCV**, **MediaPipe**, and **PyAutoGUI** that tracks 21 hand landmarks from a live webcam feed, counts raised fingers, and triggers YouTube playback and volume controls without touching the keyboard or mouse.

---

## Architecture & Gesture Mapping

1. **Webcam Frame Capture (`OpenCV`):** Reads live video frames via `cv2.VideoCapture`.
2. **Hand Landmark Extraction (`MediaPipe`):** Tracks 21 3D hand landmarks and evaluates fingertip vs. joint positions to count raised fingers (`1–5`).
3. **Debounced Media Automation (`PyAutoGUI`):** Maps finger counts to system/browser media shortcuts with state debouncing on Play/Pause and on-screen HUD overlays (`Fingers`, `Action`):

| Raised Fingers | Action | Triggered Shortcut |
|---|---|---|
| `1` | Play | `pyautogui.hotkey('space')` |
| `2` | Pause | `pyautogui.hotkey('space')` |
| `3` | Volume Up | `pyautogui.hotkey('volumeup')` |
| `4` | Volume Down | `pyautogui.hotkey('volumedown')` |
| `5` | Next Video | `pyautogui.hotkey('nexttrack')` |

Press `q` to exit the webcam window.

---

## Tech Stack

- **Language:** Python 3
- **Computer Vision:** OpenCV (`opencv-python`), MediaPipe (`mediapipe`)
- **Desktop Automation:** PyAutoGUI (`pyautogui`)

---

## Repository Structure

```text
Hand-Gesture-YouTube-Controller/
├── main.py      # Webcam capture, MediaPipe finger counting & PyAutoGUI media control
└── README.md
```

---

## Setup & Local Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/AhmedAI-Engineer/Hand-Gesture-YouTube-Controller.git
   cd Hand-Gesture-YouTube-Controller
   ```

2. **Install dependencies**
   ```bash
   pip install opencv-python mediapipe pyautogui
   ```

3. **Run the controller**
   ```bash
   python main.py
   ```

> Keep your YouTube browser tab active and in focus while using Play/Pause gestures.
