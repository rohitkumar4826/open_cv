import cv2
import numpy as np

img = cv2.imread("sharpened_image.png")

# Step 1: Light denoise
denoised = cv2.GaussianBlur(img, (3, 3), 0)

# Step 2: Unsharp mask
blur = cv2.GaussianBlur(denoised, (9, 9), 10.0)
sharpened = cv2.addWeighted(denoised, 1.6, blur, -0.6, 0)

# Step 3: CLAHE
lab = cv2.cvtColor(sharpened, cv2.COLOR_BGR2LAB)
l, a, b = cv2.split(lab)
clahe = cv2.createCLAHE(clipLimit=2.5, tileGridSize=(8,8))
l = clahe.apply(l)
final = cv2.merge((l, a, b))
final = cv2.cvtColor(final, cv2.COLOR_LAB2BGR)

# Step 4: Final sharpen
kernel = np.array([[0, -1, 0],
                   [-1, 5.2, -1],
                   [0, -1, 0]])
final = cv2.filter2D(final, -1, kernel)
# cv2.imwrite("enhanced_sketch.jpg", final)
cv2.imshow("Original", img)
cv2.imshow("Enhanced (Medium Blur)", final)
cv2.waitKey(0)
cv2.destroyAllWindows()
