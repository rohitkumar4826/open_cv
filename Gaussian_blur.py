import cv2

image= cv2.imread("sketch.jpg")

if image is None:
    print("Error: Could not load the image.")
else:
    while True:
        blurred_image= cv2.GaussianBlur(image, (3,3), 0)
        cv2.imshow("blurred image", blurred_image)
        cv2.imshow("original image",image)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Quitting......")
            break
    cv2.destroyAllWindows()