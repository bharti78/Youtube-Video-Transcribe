import streamlit as st
from dotenv import load_dotenv
import os
import re
from urllib.parse import urlparse, parse_qs
import google.generativeai as genai
from youtube_transcript_api import YouTubeTranscriptApi

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

prompt = """You are Yotube video summarizer. You will be taking the transcript text
and summarizing the entire video and providing the important summary in points
within 250 words. Please provide the summary of the text given here:  """

def extract_video_id(value):
    s = (value or "").strip()
    try:
        u = urlparse(s)
        if u.netloc and "youtube" in u.netloc:
            q = parse_qs(u.query)
            vid = q.get("v", [""])[0]
        elif u.netloc and "youtu.be" in u.netloc:
            vid = u.path.strip("/").split("/")[0]
        else:
            vid = s
        vid = re.sub(r"[^A-Za-z0-9_-]", "", vid)
        m = re.search(r"[A-Za-z0-9_-]{11}", vid)
        return m.group(0) if m else vid
    except Exception:
        return ""

def extract_transcript_details(youtube_value):
    video_id = extract_video_id(youtube_value)
    api = YouTubeTranscriptApi()
    try:
        fetched = api.fetch(video_id, languages=["en"])
    except Exception:
        tl = api.list(video_id)
        try:
            fetched = tl.find_transcript(["en"]).fetch()
        except Exception:
            fetched = None
            for t in tl:
                if t.is_translatable:
                    fetched = t.translate("en").fetch()
                    break
            if fetched is None:
                raise
    transcript = ""
    for s in fetched:
        transcript += " " + s.text
    return transcript

def _select_model():
    models = list(genai.list_models())
    supported = [m for m in models if "generateContent" in getattr(m, "supported_generation_methods", [])]
    preferred = [
        "models/gemini-1.5-flash",
        "models/gemini-1.5-pro",
        "models/gemini-1.0-pro",
    ]
    for name in preferred:
        for m in supported:
            if m.name == name or m.name.startswith(name):
                return m.name
    return supported[0].name if supported else models[0].name

def generate_gemini_content(transcript_text, prompt):
    model = genai.GenerativeModel(_select_model())
    response = model.generate_content(prompt + transcript_text)
    return response.text

st.title("YouTube Transcript to Detailed Notes Converter")
if not os.getenv("GOOGLE_API_KEY"):
    st.error("Missing GOOGLE_API_KEY in environment.")
youtube_link = st.text_input("Enter YouTube Video Link:")

video_id = extract_video_id(youtube_link) if youtube_link else ""
if video_id:
    st.image(f"http://img.youtube.com/vi/{video_id}/0.jpg")

if st.button("Get Detailed Notes"):
    try:
        transcript_text = extract_transcript_details(youtube_link)
        if transcript_text:
            summary = generate_gemini_content(transcript_text, prompt)
            st.markdown("## Detailed Notes:")
            st.write(summary)
        else:
            st.error("Transcript not available for this video.")
    except Exception as e:
        st.error(str(e))




