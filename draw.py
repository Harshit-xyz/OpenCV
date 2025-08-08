import cv2 as cv
import numpy as np
# CREATING A BLANK IMAGE

blank=np.zeros((500,500,3),dtype='uint8')
cv.imshow("blank_image",blank)

# PAINTING A BLANK IMAGE

blank[:]=69,87,30
cv.imshow("coloured_image",blank)



blank[100:200,350:400]=69,87,30
cv.imshow("some_portion_coloured_image",blank)

# CREATING A RECTANGLE


cv.rectangle(blank,(0,0),(blank.shape[1]//2,blank.shape[0]//2),(69,55,70),thickness=cv.FILLED)
cv.imshow("rectangle",blank)


# CREATING A CIRCLE


cv.circle(blank,(blank.shape[1]//2,blank.shape[0]//2),40,(0,0,255),3, )
cv.imshow("Circle",blank)



# CREATING A LINE

cv.line(blank,(0,0),(blank.shape[1]//2,blank.shape[0]//2),(255,255,255),thickness=4)
cv.imshow("line",blank)


# WRITING TEXT ON IMAGE

cv.putText(blank,"chota hathi",(250,250),cv.FONT_HERSHEY_SIMPLEX,1.0,(255,255,255),thickness=2)
cv.imshow("text",blank)


cv.waitKey(0) 