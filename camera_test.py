import cv2

print("🔍 Camera test start ho raha hai...")

# Windows ke liye DirectShow backend
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("❌ Camera open nahi ho raha")
    print("👉 Camera index change karke dekho (0 / 1)")
    exit()

print("✅ Camera opened successfully")
print("👉 'q' dabao band karne ke liye")

while True:
    ret, frame = cap.read()

    if not ret:
        print("❌ Frame receive nahi ho raha")
        break

    cv2.imshow("Camera Test Window", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("🛑 Camera test band kiya gaya")
        break

cap.release()
cv2.destroyAllWindows()
