import mediapipe as mp
import cv2,math,time
d=e=f=k1=k2=k3=k4=k5=k6=i=0


def WRITE(s):
    f=open("board.txt",'a+')
    s=s+time.ctime()+"\n"qq
    f.write(s)
    f.close()


mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands

# Use CV2 functionality to create a video stream
cap = cv2.VideoCapture(0)

# Initialize MediaPipe Hands
with mp_hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.7, min_tracking_confidence=0.8) as hands:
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
                d=e=f=k1=k2=k3=0
                last_reset_time=current_time
            if d>=20:
                d=0
                print("An input has been given, program will sleep for 2 seconds")
                print("Switching off")
                s='Input 3 '
                WRITE(s)
                time.sleep(2)
            if e>=20:
                e=0
                print("An input has been given, program will sleep for 2 seconds")
                print("Switching on party mode")
                s='Input 2 '
                WRITE(s)
                time.sleep(2)
            if f>=20:
                f=0
                print("An input has been given, program will sleep for 2 seconds")
                print("Switching on white mode")
                s='Input 1 '
                WRITE(s)
                time.sleep(2)
            if k1>=20:
                k1=0
                print("An input has been given, program will sleep for 2 seconds")
                s='Input 4 '
                WRITE(s)
                time.sleep(2)
            if k2>=20:
                k2=0
                print("An input has been given, program will sleep for 2 seconds")
                s='Input 5 '
                WRITE(s)
                time.sleep(2)
            if k3>=20:
                k3=0
                print("An input has been given, program will sleep for 2 seconds")
                s='Input 6 '
                WRITE(s)
                time.sleep(2)
            for hand_landmarks in results.multi_hand_landmarks:
                if d>=20 or e>=20 or f>=20 or k1>=20 or k2>=20 or k3>=20:
                    break
                # Draw hand landmarks on the frame
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

                # Track multiple fingers
                for finger_landmark in [mp_hands.HandLandmark.THUMB_TIP]:
                    # Get the coordinates of the finger landmark
                    landmark1 = hand_landmarks.landmark[mp_hands.HandLandmark.THUMB_TIP]
                    landmark2 = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_TIP]
                    landmark3 = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_TIP]
                    landmark4 = hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_TIP]
                    landmark5 = hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_TIP]
                    landmark6 = hand_landmarks.landmark[mp_hands.HandLandmark.RING_FINGER_PIP]
                    landmark7 = hand_landmarks.landmark[mp_hands.HandLandmark.PINKY_PIP]
                    landmark8 = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_PIP]
                    landmark9 = hand_landmarks.landmark[mp_hands.HandLandmark.MIDDLE_FINGER_MCP]
                    landmark10 = hand_landmarks.landmark[mp_hands.HandLandmark.INDEX_FINGER_PIP]

                    # Convert the relative coordinates to pixel coordinates
                    h, w, c = frame.shape
                    cx1, cy1 = int(landmark1.x * w), int(landmark1.y * h)
                    cx2, cy2 = int(landmark2.x * w), int(landmark2.y * h)
                    cx3, cy3 = int(landmark3.x * w), int(landmark3.y * h)
                    cx4, cy4 = int(landmark4.x * w), int(landmark4.y * h)
                    cx5, cy5 = int(landmark5.x * w), int(landmark5.y * h)
                    cx6, cy6 = int(landmark6.x * w), int(landmark6.y * h)
                    cx7, cy7 = int(landmark7.x * w), int(landmark7.y * h)
                    cx8, cy8 = int(landmark8.x * w), int(landmark8.y * h)
                    cx9, cy9 = int(landmark9.x * w), int(landmark9.y * h)
                    cx10, cy10 = int(landmark10.x * w), int(landmark10.y * h)
                    
                    '''if math.fabs(cx2-cx3)<8:
                        print("too close")
                        print("cx2-cx3=",cx2-cx3)'''
                    #print (math.fabs(cx1-cx10),math.fabs(cy1-cy6))
                    if math.fabs(cx1-cx2)<=35 and math.fabs(cy1-cy2)<=35:
                        print('thumb index')
                        f+=1
                    elif math.fabs(cx1-cx3)<=30 and math.fabs(cy1-cy3)<=30:
                        print('thumb middle')
                        e+=1
                    elif math.fabs(cx1-cx4)<=30 and math.fabs(cy1-cy4)<=30:
                        print('thumb ring')
                        d+=1
                    elif math.fabs(cx1-cx5)<=30 and math.fabs(cy1-cy5)<=30:
                        print('thumb pinky')
                        k1+=1
                    elif math.fabs(cx1-cx10)<=30 and math.fabs(cy1-cy10)<=30:
                        print('thumb and index pip')
                        k2+=1
                    elif math.fabs(cx1-cx7)<=30 and math.fabs(cy1-cy7)<=30:
                        print('thumb pinky pip')
                        k3+=1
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

