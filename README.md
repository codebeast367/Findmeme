# FindMeme

**FindMeme** is a fun AI-powered application that detects your facial emotion in real-time and displays a matching meme instantly. Whether you're happy, sad, angry, surprised, or just feeling neutral, FindMeme responds with the perfect meme to match your expression.

A simple Computer Vision project built using **Python**, **OpenCV**, and **DeepFace**.

---

##  Features

-  Real-time facial emotion detection
-  Displays matching memes instantly
-  Organized meme folders by emotion
-  Live webcam support
-  Lightweight and easy to use
-  Supports multiple emotions:
  - Happy
  - Sad
  - Angry
  - Surprise
  - Fear
  - Disgust
  - Neutral

---

##  Project Structure

```
FindMeme/
│
├── angry/
├── disgust/
├── fear/
├── happy/
├── neutral/
├── sad/
├── sleepy/
├── surprise/
│
├── main.py
└── README.md
```

---

##  How It Works

1. Opens your webcam.
2. Detects your face.
3. Uses **DeepFace** to analyze your emotion.
4. Finds the corresponding emotion folder.
5. Randomly selects a meme from that folder.
6. Displays your webcam and the meme side-by-side.

---

##  Built With

- Python
- OpenCV
- DeepFace
- TensorFlow
- NumPy

---

##  Installation

Clone this repository

```bash
git clone https://github.com/codebeast367/Findmeme.git
```

Go to the project folder

```bash
cd Findmeme
```

Install dependencies

```bash
pip install opencv-python deepface tensorflow numpy
```

Run the project

```bash
python main.py
```

---

##  Example

```
 You Smile
        ↓
DeepFace detects "Happy"
        ↓
FindMeme selects a random meme
        ↓
 Meme displayed beside your webcam
```

---

##  Future Improvements

-  Landmark-based expression matching
-  Stable emotion detection
-  Automatic meme captions
-  Save generated memes
-  Web version using Flask/Streamlit
-  Mobile version

---

##  Contributing

Contributions, ideas, and meme collections are always welcome!

Feel free to fork the project and create a pull request.

---

##  If you like this project...

Give it a ⭐ on GitHub!

It motivates me to build more fun AI projects.

---

Made with ❤️ by **Pavithra Sai**
