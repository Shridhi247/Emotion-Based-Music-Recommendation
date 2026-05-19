from flask import Flask, render_template, Response, redirect, url_for, send_from_directory
import cv2
from ultralytics import YOLO
import os

app = Flask(__name__)

# Camera Start
camera = cv2.VideoCapture(0)

# Load Model
model = YOLO("best.pt")

# Default Emotion
detected_emotion = "neutral"


# Home Page
@app.route('/')
def home():
    return render_template("index.html")


# Camera Page
@app.route('/camera')
def camera_page():
    return render_template("camera.html")


# Live Camera Frames
def generate_frames():
    while True:
        success, frame = camera.read()

        if not success:
            break

        else:
            ret, buffer = cv2.imencode('.jpg', frame)
            frame_bytes = buffer.tobytes()

            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' +
                   frame_bytes +
                   b'\r\n')


# Video Feed
@app.route('/video')
def video():
    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


# Detect Emotion
@app.route('/detect')
def detect():
    global detected_emotion

    success, frame = camera.read()

    if success:

        results = model(frame)

        names = model.names

        for r in results:

            boxes = r.boxes

            if len(boxes) > 0:
                cls_id = int(boxes[0].cls[0])
                detected_emotion = names[cls_id].lower()
                break

    return redirect(url_for('result'))


# Result Page
@app.route('/result')
def result():

    folder_path = f"music/{detected_emotion}"

    songs = []

    if os.path.exists(folder_path):
        songs = os.listdir(folder_path)

    return render_template(
        "result.html",
        emotion=detected_emotion,
        songs=songs
    )


# Serve Music Files
@app.route('/music/<emotion>/<filename>')
def serve_music(emotion, filename):
    return send_from_directory(
        os.path.join("music", emotion),
        filename
    )


@app.route('/thankyou')
def thankyou():
    return render_template("thankyou.html")

# Run App
if __name__ == '__main__':
    app.run(debug=True)