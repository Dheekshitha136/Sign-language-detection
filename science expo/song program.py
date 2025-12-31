import pygame
# Initialize pygame
pygame.init()

# Load the music file
List=["Downloads\\Music Expo\\Heat-Waves_192(PagalWorld).mp3",
        "Downloads\\Music Expo\\Telephone-Manipol.mp3",
        "Downloads\\Music Expo\\Pachai-Kiligal.mp3",
        "Downloads\\Music Expo\\Ranjithame-MassTamilan.dev.mp3",
        "Downloads\\Music Expo\\Surviva-MassTamilan.com.mp3"]


'''# Play the sound by writing the audio data to the stream
while data != '':
    stream.write(data)
    data = wave_file.readframes(chunk)

# Close and terminate the stream'''


import cv2
from collections import Counter
import math
import time
import mediapipe as mp

drawingModule = mp.solutions.drawing_utils
handsModule = mp.solutions.hands

mod=handsModule.Hands()


h=480
w=640

#def speak(a):
 #   tts = gTTS(text=a, lang='en')
  #  tts.save("audio.mp3")
   # os.system("mpg321 audio.mp3")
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
j=0

def playmusic(i):
    global j
    cap = cv2.VideoCapture(0)
    tip=[8,12,16,20]
    tipname=[8,12,16,20]
    fingers=[]
    finger=[]
    c1=c2=c3=c4=c5=0
    if j!=0:
        pygame.mixer.music.play()
    while True:
         #if c3 in l1:
             #pygame.mixer.music.play()
             #print("song playing")
         if c2 in l1:
             pygame.mixer.music.pause()
             print("paused")
         if c2 in l2:
             pygame.mixer.music.unpause()
             print("unpaused")
         if c3 in l2 or c3 in l1:
             if j==0:
                 pygame.mixer.music.play()
                 print("Song playing")
                 j+=1
             else:             
                 pygame.mixer.music.stop()
                 print("Song skipped")
                 break
            


         while True:

                   fingers=[]
                   finger=[]
                   up=down=0
                   ret, frame = cap.read()
                   frame1 = cv2.resize(frame, (640, 480))


                   a=findpostion(frame1)
                   b=findnameoflandmark(frame1)



                   if len(b and a)!=0:
                      finger=[]
                      if a[0][1:] < a[4][1:]:
                         finger.append(1)
                         #print (b[4])





                      else:
                         finger.append(0)



                      fingers=[]
                      for id in range(0,4):
                          if a[tip[id]][2:] < a[tip[id]-2][2:]:


                        # print(b[tipname[id]])

                             if a[tip[2]] < a[tip[2]-2]:
                                 kit.servo[0].angle = 50




                             fingers.append(1)

                          else:
                             fingers.append(0)

                   


                   x=fingers + finger
                   c=Counter(x)
                   up=c[1]
                   down=c[0]
                   #print('up',up)
               #print('down',down)


                   cv2.imshow("Frame", frame1);
                   key = cv2.waitKey(1) & 0xFF

                   '''if up==5 and down==0:
                        print("5,0")
                        c5+=1
                        break
                   if up==4 and down==1:
                        print("4,1")
                        c4+=1
                        break'''
                   if up==2 and down==3:
                        print("2,3")
                        c3+=1
                        print(c3)
                        break
                   if up==4 and down==1:
                        print("4,1")
                        c2+=1
                        print("c2=",c2)
                        break
                   '''if up==1 and down==4:
                        print("1,4")
                        c1+=1
                        break'''
while True:
    for i in List:
        pygame.mixer.music.load(i)
        playmusic(i)
    

'''if c1==5:
    print("5")
    time.sleep(5)
if c2==5:
    print("4")
    time.sleep(5)'''

'''if c4==5:
    print("4")
    time.sleep(5)
if c5==5:
    print("5")
    time.sleep(5)'''

