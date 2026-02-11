import cv2

image = cv2.imread("sharpened_image.png",cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Could not load the image.")
else:
    canny_image = cv2.Canny(image, 50, 150)
    cv2.imshow("canny edge image", canny_image)
    cv2.imshow("original image", image)
    if cv2.waitKey(0) & 0xFF == ord('q'):
        print("Quitting......")
        
cv2.destroyAllWindows()