
import mediapipe as mp
import cv2
import math
import time
import keyboard
d=0
e=0
mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands

# Use CV2 functionality to create a video stream
cap = cv2.VideoCapture(0)

# Initialize MediaPipe Hands
with mp_hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.5, min_tracking_confidence=0.7) as hands:
    last_reset_time=time.time()
    while True:
        # Read frame from video capture
        ret, frame = cap.read()

        # Flip the frame horizontally (optional, depending on your camera setup)
        frame = cv2.flip(frame, 1)

        # Convert the BGR frame to RGB for processing by MediaPipe
        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Process the frame with MediaPipe Hands
        results = hands.process(image_rgb)
        # Check if hand landmarks are detected
        if results.multi_hand_landmarks:
            current_time=time.time()
            if current_time-last_reset_time>=5:
                d=0
                e=0
                last_reset_time=current_time
            if d>=20:
                d=0
                print("An input has been given, program will sleep for 4 seconds")
                keyboard.press_and_release(']')
                time.sleep(4)
            if e>=20:
                e=0
                keyboard.press_and_release('=')
                print("An input has been given, program will sleep for 4 seconds")
                time.sleep(4)
            for hand_landmarks in results.multi_hand_landmarks:
                if d>=20 or e>=20:
                    break
                # Draw hand landmarks on the frame
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                # Track multiple fingers
                for finger_landmark in [mp_hands.HandLandmark.THUMB_TIP, mp_hands.HandLandmark.RING_FINGER_TIP]:
                    # Get the coordinates of the finger landmark
                    landmark1 = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
                    landmark2 = hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_TIP]
                    landmark3 = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]                    

                    # Convert the relative coordinates to pixel coordinates
                    h, w, c = frame.shape
                    cx1, cy1 = int(landmark1.x * w), int(landmark1.y * h)
                    cx2, cy2 = int(landmark2.x * w), int(landmark2.y * h)
                    cx3, cy3 = int(landmark3.x * w), int(landmark3.y * h)
                    
                    # Display the pixel coordinates on the frame
                    #cv2.putText(frame, f"{finger_landmark.name}: ({cx}, {cy})", (cx, cy),
                                #cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)

                    # Print the coordinates in the output shell
                    #print(f"{finger_landmark.name} - X: {cx}, Y: {cy}")
                    if math.fabs(cx1-cx2)<=35 and math.fabs(cy1-cy2)<=35:
                        print('thumb ring')
                        d+=1
                    elif math.fabs(cx1-cx3)<=30 and math.fabs(cy1-cy3)<=30:
                        print('thumb index')
                        e+=1
                    else:
                        print("EEEE")
                        

        # Display the frame
        cv2.imshow('Hand Tracking', frame)

        # Break the loop if 'q' is pressed
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# Release the video capture and close all windows
cap.release()
cv2.destroyAllWindows()
