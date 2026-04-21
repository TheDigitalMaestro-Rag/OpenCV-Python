import cv2

print("Opencv Version - ",cv2.__version__)

image = cv2.imread("D:\Raghu-Opencv\Imgsrc\image_1.jpg")

h,w = image.shape[:2]

print("Height - {}, Width = {}".format(h,w))

(B,G,R) = image[100,100]

print("R={},G={},B={}".format(R,G,B))

R = image[100,100,0]
# G = image[100,100,0]
# B = image[100,100,0]
print("R = {}".format(R))
print("G = {}".format(G))
print("B = {}".format(B))

# Region of Interest Extracting 

roi = image[100:1100,200:550]
cv2.imshow("ROI ",roi)
cv2.waitKey(0)

# Image Resizing

resize = cv2.resize(image,(500,500))
cv2.imshow("Resized Img",resize)
cv2.waitKey(0)

# Resized Img to a rectangular frame

ratio = 800/w

dim = (800, int(h*ratio))

resize_aspect = cv2.resize(image,dim)
cv2.imshow("Resized Img",resize_aspect)
cv2.waitKey(0)

output = image.copy()

rectangle = cv2.rectangle(
    output,
    (1500,900),
    (600,400),
    (255,0,0),
    2
)

cv2.imshow("Added Rect",output)
cv2.waitKey(0)

# Add Text to Img

output = image.copy()

text = cv2.putText(output,'Raghu',(500,500),

cv2.FONT_HERSHEY_COMPLEX, 4, (255,0,0),2)
cv2.imshow("Added Text",output)
cv2.waitKey(0)