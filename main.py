import cv2
import os
import random
from deepface import DeepFace
from collections import deque

BASE_DIR = os.path.dirname(__file__)
MEMES_DIR = BASE_DIR

EMOTION_MAP = {
    "happy": "happy",
    "sad": "sad",
    "angry": "angry",
    "surprise": "surprise",
    "neutral": "neutral",
    "fear": "fear",
    "disgust": "disgust"
}

def get_random_meme(emotion):
    folder = EMOTION_MAP.get(emotion, "neutral")
    path = os.path.join(MEMES_DIR, folder)

    if not os.path.exists(path):
        return None

    images = [
        f for f in os.listdir(path)
        if f.lower().endswith((".jpg", ".png", ".jpeg"))
    ]

    if not images:
        return None

    img_path = os.path.join(path, random.choice(images))
    return cv2.imread(img_path)

def main():
    cap = cv2.VideoCapture(0)

    frame_count = 0
    emotion_buffer = deque(maxlen=10)  # store last 10 emotions
    stable_emotion = "neutral"
    last_stable_emotion = None
    meme_img = None

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame_count += 1

        # Run DeepFace every 5 frames
        if frame_count % 5 == 0:
            try:
                result = DeepFace.analyze(
                    frame,
                    actions=["emotion"],
                    enforce_detection=False
                )
                detected_emotion = result[0]["dominant_emotion"]
            except Exception as e:
                print("Detection error:", e)
                detected_emotion = "neutral"

            emotion_buffer.append(detected_emotion)

            # Majority vote
            if emotion_buffer:
                stable_emotion = max(
                    set(emotion_buffer),
                    key=emotion_buffer.count
                )

        # Change meme only if stable emotion changes
        if stable_emotion != last_stable_emotion:
            meme_img = get_random_meme(stable_emotion)
            last_stable_emotion = stable_emotion

        display = frame.copy()

        if meme_img is not None:
            # Maintain aspect ratio
            h, w = meme_img.shape[:2]
            ratio = display.shape[0] / h
            new_w = int(w * ratio)

            meme_resized = cv2.resize(
                meme_img,
                (new_w, display.shape[0])
            )

            display = cv2.hconcat([display, meme_resized])

        cv2.putText(
            display,
            f"Emotion: {stable_emotion}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            2
        )

        cv2.imshow("Find The Memes - Stable Version", display)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
        elif key == ord("s"):
            cv2.imwrite("saved_meme.jpg", display)
            print("Saved screenshot!")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()