import asyncio
from pywizlight import wizlight, PilotBuilder
import mediapipe as mp
import cv2
import math
import time
import keyboard
d=0
e=0
f=0
mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands
light = wizlight("192.168.1.12", port=38899)

# Use CV2 functionality to create a video stream
cap = cv2.VideoCapture(0)

def findpostion(frame1):
    list=[]
    results = mod.process(cv2.cvtColor(frame1, cv2.COLOR_BGR2RGB))
    if results.multi_hand_landmarks != None:
       for handLandmarks in results.multi_hand_landmarks:
           drawingModule.draw_landmarks(frame1, handLandmarks, handsModule.HAND_CONNECTIONS)
           list=[]
           for id, pt in enumerate (handLandmarks.landmark):
                x = int(pt.x * w)
                y = int(pt.y * h)
                list.append([id,x,y])
    return list            





def findnameoflandmark(frame1):
     list=[]
     results = mod.process(cv2.cvtColor(frame1, cv2.COLOR_BGR2RGB))
     if results.multi_hand_landmarks != None:
        for handLandmarks in results.multi_hand_landmarks:


            for point in handsModule.HandLandmark:
                 list.append(str(point).replace ("< ","").replace("HandLandmark.", "").replace("_"," ").replace("[]",""))
     return list
l1=[5]
l2=[15]
for i in range(1000):
    l1.append(l1[-1]+20)
    l2.append(l2[-1]+20)
    

tip=[8,12,16,20]
tipname=[8,12,16,20]
fingers=[]
finger=[]
c1=c2=c3=c4=c5=0

# Initialize MediaPipe Hands
with mp_hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.8, min_tracking_confidence=0.7) as hands:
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
                f=0
                last_reset_time=current_time
            if d>=20:
                d=0
                print("An input has been given, program will sleep for 2 seconds")
                print("Switching off")
                async def main():
                    await light.turn_off()

                loop = asyncio.get_event_loop()
                loop.run_until_complete(main())

                #keyboard.press_and_release('*')
                time.sleep(2)
            if e>=20:
                e=0
                print("An input has been given, program will sleep for 2 seconds")
                print("Switching on party mode")
                async def main():
                    await light.turn_on(PilotBuilder(scene = 4))
                loop = asyncio.get_event_loop()
                loop.run_until_complete(main())

                #keyboard.press_and_release('/')
                
                time.sleep(2)
            if f>=20:
                f=0
                print("An input has been given, program will sleep for 2 seconds")
                print("Switching on white mode")
                async def main():
                    await light.turn_on(PilotBuilder(warm_white = 255))
                loop = asyncio.get_event_loop()
                loop.run_until_complete(main())

                #keyboard.press_and_release('/')
                
                time.sleep(2)
            if c3 in l1:
                pygame.mixer.music.play()
                print("song playing")
            if c2 in l1:
                pygame.mixer.music.pause()
                print("paused")
            if c2 in l2:
                 pygame.mixer.music.unpause()
                 print("unpaused")         
            if c3 in l2:
                 pygame.mixer.music.stop()
                 print("song stopped")
            
            for hand_landmarks in results.multi_hand_landmarks:
                if d>=20 or e>=20 or f>=20:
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

                    # Convert the relative coordinates to pixel coordinates
                    h, w, c = frame.shape
                    cx1, cy1 = int(landmark1.x * w), int(landmark1.y * h)
                    cx2, cy2 = int(landmark2.x * w), int(landmark2.y * h)
                    cx3, cy3 = int(landmark3.x * w), int(landmark3.y * h)
                    cx4, cy4 = int(landmark4.x * w), int(landmark4.y * h)
                    cx5, cy5 = int(landmark5.x * w), int(landmark5.y * h)
                    
                    # Display the pixel coordinates on the frame
                    #cv2.putText(frame, f"{finger_landmark.name}: ({cx}, {cy})", (cx, cy),
                                #cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)

                    # Print the coordinates in the output shell
                    #print(f"{finger_landmark.name} - X: {cx}, Y: {cy}")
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
                        #e+=1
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
