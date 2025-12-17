# 🎬 YouTube Video Transcribe

A Python web application that allows you to **transcribe YouTube videos into text** quickly and easily. Simply enter a YouTube video URL and get the transcript — perfect for **note-taking, studying, content creation, or research**.

---
# 📸 Screenshots
# 🏠 Transcript Page
<img width="1276" height="731" alt="image" src="https://github.com/user-attachments/assets/2be56c74-e74e-41e4-a19f-8d2fe70576dc" />


# 📝 Transcription Result
<img width="1069" height="779" alt="image" src="https://github.com/user-attachments/assets/345f7a0f-8d0e-441e-acd3-745a41523a87" />
<img width="1152" height="876" alt="image" src="https://github.com/user-attachments/assets/15e90df5-0620-4b23-9dd4-842ae4d992c4" />


---

## 📌 Features

- ✅ Transcribe any public YouTube video into text
- ✅ Simple and user-friendly interface
- ✅ Automatically fetches captions or generates transcript
- ✅ Works with auto-generated subtitles
- ✅ Download or copy transcript easily

---

## 🧠 How It Works

1. The app fetches the captions of the given YouTube video using the **`youtube-transcript-api`**.
2. If no captions are available, it can generate a transcript using speech-to-text (if implemented).
3. Displays the transcript in a clean and readable format on the frontend.

---

## 💻 Tech Stack

| Technology             | Purpose                         |
|------------------------|---------------------------------|
| Python                 | Backend logic                   |
| Flask                  | Web framework                   |
| youtube-transcript-api | Fetch YouTube video transcripts |


---

## 📥 Installation

1. **Clone the repository and navigate to the project directory**
```bash
git clone https://github.com/bharti78/Youtube-Video-Transcribe.git
cd Youtube-Video-Transcribe
```

2. **Create and activate a virtual environment**
```bash
python -m venv venv
# On macOS / Linux
source venv/bin/activate
# On Windows
venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

1. Run the application:
```bash
python -m streamlit run apps.py
```

2. Open your browser and go to:
```
Local URL: http://localhost:8501
Network URL: http://192.168.29.156:8501
```

3. Paste a YouTube video URL and click **Transcribe**. The transcript will appear directly on the page.

---

## 📁 Project Structure

```
Youtube-Video-Transcribe/
├── apps.py                 # Main application file
├── requirements.txt        # Python dependencies
├── .env
└── README.md               # Project documentation
```

---

---

## 📜 License

This project is licensed under the **MIT License** — see the `LICENSE` file for details.

---

⭐ **If you like this project, give it a star on GitHub!**
