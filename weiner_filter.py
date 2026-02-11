import cv2
import numpy as np

img = cv2.imread("sharpened_image.png", 0)  # grayscale
img = img / 255.0

def gaussian_psf(size=21, sigma=5):
    ax = np.linspace(-(size // 2), size // 2, size)
    xx, yy = np.meshgrid(ax, ax)
    psf = np.exp(-(xx**2 + yy**2) / (2 * sigma**2))
    return psf / psf.sum()

psf = gaussian_psf()

def wiener_filter(img, psf, K=0.01):
    img_fft = np.fft.fft2(img)
    psf_fft = np.fft.fft2(psf, s=img.shape)
    psf_fft_conj = np.conj(psf_fft)

    wiener = psf_fft_conj / (np.abs(psf_fft)**2 + K)
    result = np.fft.ifft2(img_fft * wiener)
    return np.abs(result)

result = wiener_filter(img, psf)

result = np.clip(result * 255, 0, 255).astype(np.uint8)

cv2.imshow("Blurred", (img * 255).astype(np.uint8))
cv2.imshow("Wiener Result", result)
cv2.waitKey(0)
cv2.destroyAllWindows()
