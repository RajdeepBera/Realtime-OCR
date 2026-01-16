import pytesseract
import cv2
import matplotlib.pyplot as plt

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

img = cv2.imread('demo.png')


img2char = pytesseract.image_to_string(img)

imgbox = pytesseract.image_to_boxes(img)
print(imgbox)

imgH, imgW,_ = img.shape
img.shape

for boxes in imgbox.splitlines():
    boxes = boxes.split(' ')
    x, y, w, h = int(boxes[1]), int(boxes[2]), int(boxes[3]), int(boxes[4])
    cv2.rectangle(img, (x,imgH-y), (w,imgH-h), (0,0,225), 4)
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 1
    color = (255, 0, 0)
    thickness = 2
    org = (50, 50)
    cv2.putText(img, img2char, org, font, font_scale, color, thickness, cv2.LINE_AA)

plt.imshow(img)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))