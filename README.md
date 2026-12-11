# Hand Gesture YouTube Controller

A real-time touchless media controller built with **OpenCV**, **MediaPipe**, and **PyAutoGUI** that tracks 21 hand landmarks from a live webcam feed, counts raised fingers using handedness-aware detection, and triggers debounced YouTube playback and volume controls without touching the keyboard or mouse.

---

## Architecture & Gesture Mapping

1. **Webcam Frame Capture (`OpenCV`):** Reads live video frames via `cv2.VideoCapture(0)` with read-failure handling and guaranteed cleanup (`hands.close()`, `cap.release()`, `cv2.destroyAllWindows()`).
2. **Hand Landmark Extraction (`MediaPipe`):** Configured with `max_num_hands=1`, `min_detection_confidence=0.7`, and `min_tracking_confidence=0.7`. Evaluates fingertip vs. joint positions and uses `results.multi_handedness` (`Right` vs. `Left`) for accurate thumb detection.
3. **Debounced Media Automation (`PyAutoGUI`):** Maps finger counts (`1–5`) to YouTube/media shortcuts with per-gesture `time.time()` cooldowns, edge-triggering on Play/Pause & Mute/Unmute (resetting `previous_finger_count = None` whenever no hand is detected), and on-screen HUD overlays (`Fingers`, `Action`):

| Raised Fingers | Action | Triggered Shortcut | Debounce / Cooldown |
|---|---|---|---|
| `1` | Play / Pause | `pyautogui.press('k')` | Edge-triggered + `1.0s` cooldown |
| `2` | Mute / Unmute | `pyautogui.press('m')` | Edge-triggered + `1.0s` cooldown |
| `3` | Volume Up | `pyautogui.press('volumeup')` | `0.35s` cooldown |
| `4` | Volume Down | `pyautogui.press('volumedown')` | `0.35s` cooldown |
| `5` | Next Video | `pyautogui.press('nexttrack')` | `1.2s` cooldown |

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
├── main.py           # Webcam capture, MediaPipe finger counting & debounced PyAutoGUI control
├── requirements.txt  # Pinned Python dependencies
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
   pip install -r requirements.txt
   ```

3. **Run the controller**
   ```bash
   python main.py
   ```

> Keep your YouTube browser tab active and in focus while using Play/Pause (`k`) and Mute/Unmute (`m`) gestures.
