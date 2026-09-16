import cv2
import time
import PoseEstimationModule as pm



cap = cv2.VideoCapture('PoseVideos/2.mp4')
pTime = 0
detector = pm.PoseDetector()

while True:
    success, img = cap.read()
    img = cv2.resize(img, (600, 600))

    img = detector.findPose(img)
    lmList = detector.findPosition(img)
    print(lmList[14])
    cv2.circle(img, (lmList[14][1],lmList[14][2]),15,(0,0,255), cv2.FILLED)

    cTime = time.time()
    fps = 1 / (cTime - pTime)
    pTime = cTime

    cv2.putText(img, str(int(fps)), (70, 50), cv2.FONT_HERSHEY_PLAIN,
                   3, (255, 0, 0), 3)

    cv2.imshow('Pose Estimation', img)
    cv2.waitKey(1)