import cv2
import numpy as np
import matplotlib.pyplot as plt
def display_image(title,image):
   """utility function to display a image"""
   plt.figure(figsize=(10, 10))
   if len(image.shape)==2:
       plt.imshow(image, cmap='gray')
   else:
       plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
   plt.title(title)
   plt.axis('off')
   plt.show()
def interactive_edge_detection(image_path):
    image = cv2.imread(image_path)
    if image is None:
        print("Error: Could not load image.")
        return
    gray_image=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    display_image("Original Image",gray_image)
    print("Select option")
    print("1: sobel Edge Detection")
    print("2: Canny Edge Detection")
    print("3: Laplacian Edge Detection")
    print("4. gaussian smoothing")
    print("5. median filtering")
    print("6. exit")
    while True:
      choice=input("Enter your choice: ")
      if choice=="1":
        sobelx=cv2.Sobel(gray_image,cv2.CV_64F,1,0,ksize=5)
        sobely=cv2.Sobel(gray_image,cv2.CV_64F,0,1,ksize=5)
        combined_sobel=cv2.bitwise_or(sobelx.astype(np.uint8),sobely.astype(np.uint8))
        display_image("Sobel Edge Detection",combined_sobel)
      elif choice=="2":
        print("adjust the threshold values")
        low_threshold=int(input("Enter the low threshold value: "))
        upper_threshold=int(input("Enter the upper threshold value: "))
        edges=cv2.Canny(gray_image,low_threshold,upper_threshold)
        display_image("Canny Edge Detection",edges)
      elif choice=="3":
        laplacian=cv2.Laplacian(gray_image,cv2.CV_64F)
        display_image("Laplacian Edge Detection",np.abs(laplacian).astype(np.uint8))
      elif choice=="4":
        print("adjust the kernel size:")
        kernel_size=int(input("Enter the kernel size: "))
        blurred_image=cv2.GaussianBlur(gray_image,(kernel_size,kernel_size),0)
        display_image("Gaussian Smoothing",blurred_image)
      elif choice=="5":
        print("adjust the kernel size:")
        kernel_size=int(input("Enter the kernel size: "))
        median_image=cv2.medianBlur(gray_image,kernel_size)
        display_image("Median Filtering",median_image)
      elif choice=="6":
        print("exiting...")
        break
      else:
        print("Invalid choice. Please try again.")
interactive_edge_detection("landscape.jpg")
        