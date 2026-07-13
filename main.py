import time
import pyautogui
import cv2
import mediapipe as mp
from pynput.keyboard import Controller, Key 

# Keyboard controller
keyboard = Controller()

# MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

# Webcam
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(cv2.CAP_PROP_FPS, 30)
prev_time=0 
while True:
    success, frame = cap.read()

    if not success:
        print("Camera Error")
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand,
                mp_hands.HAND_CONNECTIONS
            )

            # Hand landmarks
            index_tip = hand.landmark[8]
            index_pip = hand.landmark[6]

            thumb_tip = hand.landmark[4]
            thumb_ip = hand.landmark[3]

            middle_tip = hand.landmark[12]
            middle_pip = hand.landmark[10]

            ring_tip = hand.landmark[16]
            ring_pip = hand.landmark[14]

            pinky_tip = hand.landmark[20]
            pinky_pip = hand.landmark[18]

            h, w, _ = frame.shape

            x = int(index_tip.x * w)
            y = int(index_tip.y * h)

            cv2.circle(frame, (x, y), 10, (0, 255, 0), -1)

            # LEFT
            if x < w // 3:
                keyboard.press('a')
                keyboard.release('a')

                cv2.putText(
                    frame,
                    "LEFT",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )

            # RIGHT
            elif x > 2 * w // 3:
                keyboard.press('d')
                keyboard.release('d')

                cv2.putText(
                    frame,
                    "RIGHT",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2
                )

            # JUMP (Thumb Up)
            if thumb_tip.y < thumb_ip.y:
                keyboard.press(' ')
                keyboard.release(' ')

                cv2.putText(
                    frame,
                    "JUMP",
                    (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (255, 0, 0),
                    2
                )

            # RELOAD (Three Fingers Up)
            if (
               index_tip.y < index_pip.y and
               middle_tip.y < middle_pip.y and
               ring_tip.y < ring_pip.y
      ):
             keyboard.press('r')
             keyboard.release('r')

             cv2.putText(
                 frame,
                 "RELOAD",
                 (20, 120),
                 cv2.FONT_HERSHEY_SIMPLEX,
                 1,
                (0, 0, 255),
                2
        )   
            # SHOOT (Two Fingers Up)
            if (
               index_tip.y < index_pip.y and
               middle_tip.y < middle_pip.y and
               ring_tip.y > ring_pip.y
            ):
               pyautogui.click()

               cv2.putText(
                 frame,
                 "SHOOT",
                 (20, 160),
                 cv2.FONT_HERSHEY_SIMPLEX,
                 1,
                 (255, 0, 255),
                 2
                ) 
            # SPRINT (Open Palm)
            if (
               thumb_tip.y < thumb_ip.y and
               index_tip.y < index_pip.y and
               middle_tip.y < middle_pip.y and
               ring_tip.y < ring_pip.y and
               pinky_tip.y < pinky_pip.y
         ):
               keyboard.press(Key.shift)
               keyboard.release(Key.shift)

               cv2.putText(
                 frame,
                 "SPRINT",
                 (20, 200),
                 cv2.FONT_HERSHEY_SIMPLEX,
                 1,
                 (0, 255, 0),
                 2
             )
            # STOP (Fist)
            if (
               thumb_tip.y > thumb_ip.y and
               index_tip.y > index_pip.y and
               middle_tip.y > middle_pip.y and
               ring_tip.y > ring_pip.y and
               pinky_tip.y > pinky_pip.y
         ):

               keyboard.release('w')
               keyboard.release('a')
               keyboard.release('d')
               keyboard.release(Key.shift)

               cv2.putText(
                 frame,
                 "STOP",
                 (20, 240),
                 cv2.FONT_HERSHEY_SIMPLEX,
                 1,
                 (0, 0, 255),
                 2
                )

            # FORWARD (Index Finger Up)
            if index_tip.y < index_pip.y:
               keyboard.press('w')
               keyboard.release('w')

               cv2.putText(
                   frame,
                   "FORWARD",
                   (20, 120),
                   cv2.FONT_HERSHEY_SIMPLEX,
                   1,
                   (0, 255, 255),
                   2
                )    
            # BACKWARD (S)
            if index_tip.y > index_pip.y:
               keyboard.press('s')
               keyboard.release('s')

               cv2.putText(
                   frame,
                   "BACKWARD",
                   (20,160),
                   cv2.FONT_HERSHEY_SIMPLEX,
                   1,
                   (255,255,0),
                   2 
      )
               curr_time = time.time()
               fps = 1 / (curr_time - prev_time) if curr_time != prev_time else 0
               prev_time = curr_time

               cv2.putText(
                 frame,
                 f"FPS: {int(fps)}",
                 (450, 40),
                 cv2.FONT_HERSHEY_SIMPLEX,
                 1,
                 (255, 255, 255),
                 2
           )
    cv2.imshow("Virtual Game Controller", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break 

cap.release()
cv2.destroyAllWindows()