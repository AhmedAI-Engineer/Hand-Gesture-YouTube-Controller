import time
import cv2
import mediapipe as mp
import pyautogui

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Could not open webcam (index 0).")

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7,
)
mp_draw = mp.solutions.drawing_utils

tip_ids = [4, 8, 12, 16, 20]

previous_finger_count = None
current_action = ""
last_trigger_times = {
    1: 0.0,
    2: 0.0,
    3: 0.0,
    4: 0.0,
    5: 0.0,
}
COOLDOWNS = {
    1: 1.0,   # Play/Pause ('k')
    2: 1.0,   # Mute/Unmute ('m')
    3: 0.35,  # Volume Up ('volumeup')
    4: 0.35,  # Volume Down ('volumedown')
    5: 1.2,   # Next Video ('nexttrack')
}

failed_reads = 0

try:
    while True:
        success, img = cap.read()
        if not success or img is None:
            failed_reads += 1
            if failed_reads >= 30:
                print("Repeated camera read failures; exiting.")
                break
            continue
        failed_reads = 0

        img = cv2.flip(img, 1)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        fingers = []

        if results.multi_hand_landmarks:
            for idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
                mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                h, w, _ = img.shape
                lm_list = [
                    (lm_id, int(lm.x * w), int(lm.y * h))
                    for lm_id, lm in enumerate(hand_landmarks.landmark)
                ]

                if lm_list:
                    handedness_label = "Right"
                    if results.multi_handedness and idx < len(results.multi_handedness):
                        handedness_label = (
                            results.multi_handedness[idx].classification[0].label
                        )

                    # Thumb detection accounting for handedness in mirrored frame
                    if handedness_label == "Right":
                        thumb_open = lm_list[tip_ids[0]][1] < lm_list[tip_ids[0] - 1][1]
                    else:
                        thumb_open = lm_list[tip_ids[0]][1] > lm_list[tip_ids[0] - 1][1]
                    fingers.append(1 if thumb_open else 0)

                    # Index, middle, ring, pinky
                    for tip_idx in range(1, 5):
                        if lm_list[tip_ids[tip_idx]][2] < lm_list[tip_ids[tip_idx] - 2][2]:
                            fingers.append(1)
                        else:
                            fingers.append(0)

            if fingers:
                total_fingers = fingers.count(1)
                cv2.putText(
                    img,
                    f"Fingers: {total_fingers}",
                    (10, 70),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    2,
                    (255, 0, 0),
                    3,
                )

                now = time.time()

                if (
                    total_fingers == 1
                    and previous_finger_count != 1
                    and now - last_trigger_times[1] >= COOLDOWNS[1]
                ):
                    pyautogui.press("k")
                    last_trigger_times[1] = now
                    current_action = "Play / Pause"

                elif (
                    total_fingers == 2
                    and previous_finger_count != 2
                    and now - last_trigger_times[2] >= COOLDOWNS[2]
                ):
                    pyautogui.press("m")
                    last_trigger_times[2] = now
                    current_action = "Mute / Unmute"

                elif (
                    total_fingers == 3
                    and now - last_trigger_times[3] >= COOLDOWNS[3]
                ):
                    pyautogui.press("volumeup")
                    last_trigger_times[3] = now
                    current_action = "Volume Up"

                elif (
                    total_fingers == 4
                    and now - last_trigger_times[4] >= COOLDOWNS[4]
                ):
                    pyautogui.press("volumedown")
                    last_trigger_times[4] = now
                    current_action = "Volume Down"

                elif (
                    total_fingers == 5
                    and now - last_trigger_times[5] >= COOLDOWNS[5]
                ):
                    pyautogui.press("nexttrack")
                    last_trigger_times[5] = now
                    current_action = "Next Video"

                previous_finger_count = total_fingers
        else:
            # Reset edge-trigger state whenever no hand is detected
            previous_finger_count = None

        if current_action:
            cv2.putText(
                img,
                f"Action: {current_action}",
                (10, 150),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2,
            )

        cv2.imshow("Hand Gesture YouTube Controller", img)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    hands.close()
    cap.release()
    cv2.destroyAllWindows()
