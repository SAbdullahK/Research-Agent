import os
import time
import requests
import pdfplumber
import streamlit as st
from google.genai import Client
from youtube_transcript_api import YouTubeTranscriptApi
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from dataclasses import dataclass

# Load environment variables
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Gemini client
client = Client(api_key=GOOGLE_API_KEY)


@dataclass
class Post:
    platform: str
    content: str


def get_transcript(video_id: str) -> str:
    """Fetch transcript from YouTube video"""
    try:
        ytt_api = YouTubeTranscriptApi()
        fetched_transcript = ytt_api.fetch(video_id)
        transcript_text = " ".join(
            snippet["text"] if isinstance(snippet, dict) else snippet.text
            for snippet in fetched_transcript
        )
        return transcript_text
    except Exception as e:
        return f"❌ Failed to fetch transcript: {str(e)}"


def extract_pdf_text(file) -> str:
    """Extract text from a PDF file using pdfplumber."""
    try:
        pdf_text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                pdf_text += page.extract_text() or ""
        return pdf_text.strip() if pdf_text else "❌ No readable text found in PDF."
    except Exception as e:
        return f"❌ Failed to extract text from PDF File: {str(e)}"


def extract_from_web(url: str) -> str:
    """Extract text from a web page"""
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/120.0.0.0 Safari/537.36"
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = soup.find_all("p")

        # Take first 10 non-empty paragraphs
        web_text = " ".join(
            p.get_text().strip()
            for p in paragraphs[:10]
            if p.get_text().strip()
        )
        return web_text if web_text else "❌ No readable text found on this page."
    except Exception as e:
        return f"❌ Failed to extract text from URL: {str(e)}"


def generate_research_points(source_text: str, platform: str, user_query: str,
                             retries: int = 3, delay: int = 5) -> Post:
    """Send text to Gemini and generate summarized points"""
    for attempt in range(1, retries + 1):
        try:
            prompt = (
                f"You are a helpful assistant that reads from {platform} and summarizes "
                f"the text into precise, concise, and meaningful points.\n\n"
                f"Here is a user query: {user_query}\n\n"
                f"Here is the text:\n{source_text}"
            )

            response = client.models.generate_content(
                model="gemini-1.5-flash",
                contents=[prompt],
            )

            return Post(platform=platform, content=response.text.strip())

        except Exception as e:
            if attempt == retries:
                return Post(platform=platform, content=f"❌ Failed after {attempt} attempts: {str(e)}")
            time.sleep(delay)


def runner_agent(source_text: str, platform: str, user_query: str) -> Post:
    """Main agent runner"""
    if source_text.startswith("❌"):
        return Post(platform=platform, content=source_text)
    return generate_research_points(source_text, platform, user_query)


# ---------------- STREAMLIT UI ---------------- #
st.title("📚 Research Agent")
st.write("Summarize PDFs, YouTube videos, and Web Pages using Gemini AI.")

platform = st.selectbox("Select Platform", ["pdf", "youtube", "web page"])
user_query = st.text_input("Enter your question")

text = ""

if platform == "pdf":
    pdf_file = st.file_uploader("Upload a PDF", type=["pdf"])
    if pdf_file is not None:
        text = extract_pdf_text(pdf_file)

elif platform == "youtube":
    video_id = st.text_input("Enter YouTube Video ID")
    if video_id:
        text = get_transcript(video_id)

elif platform == "web page":
    url = st.text_input("Enter Web Page URL")
    if url:
        text = extract_from_web(url)


if st.button("Run Research Agent"):
    if text:
        st.write(f"✅ Extracted text length: {len(text)} characters")
        result = runner_agent(text, platform, user_query)
        st.subheader("🔎 Research Agent Result")
        st.write(result.content)
    else:
        st.error("❌ No text extracted. Please provide valid input.")
