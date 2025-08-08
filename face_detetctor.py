import cv2 as cv
# img=cv.imread("C:\\Users\\DELL\\OneDrive\\Desktop\\photo_2023-04-24_22-51-40.jpg")
# img=cv.resize(img,(1000,750))
# cv.imshow("orignal img",img)
# gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
# cv.imshow("gray img",gray)
haar_cascade=cv.CascadeClassifier("C:\\Users\\DELL\\OneDrive\\Desktop\\programing languages\\OPEN-CV\\haar_face.xml")
# faces_rect=haar_cascade.detectMultiScale(gray,1.1,minNeighbors=3)
# print(f"number of faces found = {len(faces_rect)}")
# for(x,y,w,h) in faces_rect:
#     cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),thickness=2)
#     cv.imshow("detected faces",img)



vid=cv.VideoCapture(0)
while True:
        isTrue,frame=vid.read() 
        gray=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
        faces_rect=haar_cascade.detectMultiScale(gray,1.1,minNeighbors=3)
        for(x,y,w,h) in faces_rect:
            cv.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),thickness=2)
            cv.imshow("detected faces",frame)
        if cv.waitKey(20) & 0xFF==ord('d'):
            break
vid.release()
cv.destroyAllWindows()

cv.waitKey(0)



