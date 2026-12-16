import cv2 as cv

img = cv.imread("cat.png")

if img is not None:
    cv.imshow("Robot Vision System", img)
    print("Img loaded seccesfully")
    print(img.shape)
    gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
    cv.imshow("Gray scale", gray)
    cv.waitKey(0)
    cv.imwrite("grayscale.png",gray)

    cv.destroyAllWindows()
else:
    print("\033[91m ERROR:unable to load Img or not found \033[0m")    