import cv2
import numpy as np
import time
import PoseEstimationModule as pm

cap = cv2.VideoCapture('AiTrainer/6.mp4')

detector = pm.PoseDetector()
count = 0
dir = 0 ## Dir num 0 -> going up ||And|| Dir num 1 -> going down
pTime = 0
while True:
    success, img = cap.read()
    img = cv2.resize(img, (1280, 720))
    #img = cv2.imread('AiTrainer/1.jpg')

    img = detector.findPose(img, draw=False)
    lmList = detector.findPosition(img, draw=False)
    #print(lmList)

    if len(lmList) != 0:
        ## Right Arm
        angle = detector.findAngle(img,12,14,16)
        ## Left Arm
        #detector.findAngle(img, 11, 13, 15)

        per = np.interp(angle,(210,310),(0,100))
        bar = np.interp(angle,(210,310),(650,100))
        #print(per)

        ##Check For The Dumbbell Curls
        color = (255,0,255)
        if per == 100:
            color = (0,255,0)
            if dir == 0:
                count += 0.5
                dir = 1
        if per ==0:
            color = (0, 255, 0)
            if dir == 1:
                count += 0.5
                dir = 0
        #print(count)

        ## Draw Bar
        cv2.rectangle(img, (1100, 100), (1175, 650), color, 3)
        cv2.rectangle(img, (1100, int(bar)), (1175, 650), color, cv2.FILLED)
        cv2.putText(img, f'{int(per)}%', (1100, 75), cv2.FONT_HERSHEY_PLAIN, 4, color, 4)

        ##  Draw Curl Count
        cv2.rectangle(img,(0,450),(250,720),(0,255,0),cv2.FILLED)
        cv2.putText(img, f'{int(count)}', (45, 670), cv2.FONT_HERSHEY_PLAIN, 15, (255, 0, 0), 25)

        #cv2.putText(img,f'{int(count)}',(70,100),cv2.FONT_HERSHEY_PLAIN,8,(255,0,0),5)

    CTime = time.time()
    fps = 1/(CTime-pTime)
    pTime = CTime
    #cv2.putText(img, f'{fps}', (100, 120), cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 1)

    cv2.imshow('Image', img)
    cv2.waitKey(1)

