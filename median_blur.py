import cv2

image = cv2.imread("sharpened_image.png")

if image is None:
    print("Error: Could not load the image.")
else:
    median_blurred_image = cv2.medianBlur(image, 5)
    # cv2.imwrite("median_blurred_image.png", median_blurred_image)
    cv2.imshow("median blurred image", median_blurred_image)
    cv2.imshow("original image", image)
    if cv2.waitKey(0) & 0xFF == ord('q'):
        print("Quitting......")
cv2.destroyAllWindows()