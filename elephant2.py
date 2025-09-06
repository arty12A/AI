import cv2

cap = cv2.VideoCapture('elephant2.mp4')

frame_count = 0 #สร้างตัวเก็บ frame

while cap.isOpened() and frame_count < 10: 
    ret , frame = cap.read()
    if ret:
        gray_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY) #แปลงเป็นgrayscale
        cv2.imwrite(f'frame_{frame_count:02d}.jpg', gray_frame) #กำหนดให้บันทึกเป็น jpg

        cv2.imshow('Grayscale Frame', gray_frame) 
        if cv2.waitKey(delay=25) & 0xFF == ord('q'):
            break
        
        frame_count += 1

    
cap.release()
cv2.destroyAllWindows()
    


