try:
    with open("D:/Silent-Face-Anti-Spoofing-master/Resources/detection_model/Widerface-RetinaFace.caffemodel",
              'rb') as f:
        print("File is accessible.")
except Exception as e:
    print(f"Error accessing file: {e}")
