import cv2 as cv

img = cv.imread("cat.png")
cv.imshow("Robot Vision System", img)

print(img.shape)
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("Gray scale", gray)
cv.waitKey(0)
cv.imwrite("grayscale.png",gray)

cv.destroyAllWindows()