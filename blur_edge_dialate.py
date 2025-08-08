import cv2 as cv
img=cv.imread("C:\\Users\\DELL\\Downloads\\wallpaperflare.com_wallpaper (5).jpg")
cv.imshow("orignal image",img)

# BLURRING AN IMAGE

blur=cv.GaussianBlur(img,(5,5),cv.BORDER_DEFAULT)
cv.imshow("blur image",blur)

# EDGE CASCADING

canny=cv.Canny(blur,125,175)
cv.imshow("edge image",canny)

# DIALATING AN IMAGE

dialated=cv.dilate(canny,(3,3),iterations=2)
cv.imshow("dialated image",dialated)
cv.waitKey(0)

