# 📚 Research Agent

An AI-powered research assistant with a clean **Streamlit UI**, built to help you extract, process, and summarize information from multiple sources — YouTube videos, PDF files, and websites — all powered by **Google Gemini**.

## ✨ Features

* 🎥 **YouTube Transcript Fetching** – Extract transcripts directly from YouTube videos.
* 📄 **PDF Parsing** – Read and process PDF files with `PyPDF2`.
* 🌐 **Web Scraping** – Fetch and extract content from websites using `BeautifulSoup4`.
* 🤖 **Gemini AI Integration** – Summarize, analyze, and generate insights with `google-genai`.
* 🖥 **Streamlit UI** – Simple, interactive interface for uploading files, pasting links, and viewing AI results.
* 🛠 **Error Handling** – Clear error messages when transcripts are disabled, videos unavailable, or files unsupported.

## 🗂 Project Structure

```
Research-Agent/
│── main.py              # Backend logic
│── streamlit_app.py     # Streamlit UI
│── requirements.txt     # Dependencies
│── utils/
│   ├── youtube_tools.py # YouTube transcript handling
│   ├── pdf_tools.py     # PDF extraction
│   ├── web_tools.py     # Web scraping
│   └── ai_tools.py      # Gemini integration
│── README.md            # Project documentation
```

## ⚡ Installation

Clone the repository and set up a virtual environment:

```bash
git clone https://github.com/yourusername/research-agent.git
cd research-agent

# Create virtual environment
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt
```

## 🚀 Usage

Run the **Streamlit app**:

```bash
streamlit run streamlit_app.py
```

Open your browser at `http://localhost:8501` to interact with the Research Agent.

✅ Example Output:

```text
Extracted text length: 2500 characters
🔎 Gemini Summary:
"This video discusses how AI agents transform research workflows..."
```

## 📦 Dependencies

* `streamlit`
* `google-genai`
* `youtube-transcript-api`
* `PyPDF2`
* `beautifulsoup4`
* `requests`
* `python-dotenv`

Install them all with:

```bash
pip install -r requirements.txt
```

## 🔮 Future Improvements

* Multi-language transcript support.
* Export results to PDF/Word.
* Add citation finder & reference manager.
* Deploy online (Streamlit Cloud / Hugging Face Spaces).

---

