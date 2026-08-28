# 🔍 VerifAI – AI Powered Fact-Checking Platform

VerifAI is an AI-powered fact-checking web application that verifies the credibility of textual claims using Large Language Models (LLMs) and trusted online sources. It retrieves relevant information from trusted websites, analyzes the claim using an AI model, and provides a credibility assessment, confidence score, reasoning, and verification sources.

---

# 🚀 Features

- ✅ AI-powered fact checking using Hugging Face LLM
- ✅ Google Search integration using Serper API
- ✅ Uses trusted websites (Wikipedia, Reuters, BBC, AP News, etc.)
- ✅ Confidence score for each claim
- ✅ AI-generated reasoning
- ✅ Clickable verification source links
- ✅ Reddit post verification
- ✅ WhatsApp verification support (Twilio)
- ✅ FastAPI backend
- ✅ Responsive user interface

---

# 🛠 Technologies Used

### Backend
- Python
- FastAPI
- Uvicorn

### AI
- Hugging Face Inference Router
- Qwen2.5-7B-Instruct

### APIs
- Google Serper API
- Reddit API (PRAW)
- Twilio WhatsApp API

### Frontend
- HTML
- CSS
- JavaScript
- Jinja2 Templates

### Libraries
- Requests
- python-dotenv
- PRAW
- Twilio

---

# 📂 Project Structure

```
verify-ai-pro/
│
├── services/
│   ├── huggingface_service.py
│   ├── serper_service.py
│   ├── reddit_service.py
│   ├── verifier.py
│
├── templates/
│   ├── index.html
│   ├── result.html
│   ├── whatsapp.html
│   ├── whatsapp_result.html
│
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│
├── backend.py
├── config.py
├── requirements.txt
├── README.md
└── .env
```

---

# ⚙ Installation

## 1. Clone the repository

```bash
git clone https://github.com/yourusername/verifai.git

cd verifai
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Create a `.env` File

Add the following variables:

```env
HUGGINGFACE_API_KEY=your_huggingface_api_key

SERPER_API_KEY=your_serper_api_key

REDDIT_CLIENT_ID=your_client_id
REDDIT_CLIENT_SECRET=your_client_secret
REDDIT_USER_AGENT=your_user_agent
REDDIT_USERNAME=your_username
REDDIT_PASSWORD=your_password

TWILIO_ACCOUNT_SID=your_account_sid
TWILIO_AUTH_TOKEN=your_auth_token
TWILIO_WHATSAPP_NUMBER=your_twilio_whatsapp_number
```

---

## 5. Run the Application

```bash
uvicorn backend:app --reload
```

Open your browser:

```
http://127.0.0.1:8000
```

---

# 📸 Screenshots

## Home Page

Add screenshot here.

Example:

```
screenshots/home.png
```

---

## Fact Check Result

Add screenshot here.

---

## Reddit Verification

Add screenshot here.

---

## WhatsApp Verification

Add screenshot here.

---

# 🔄 Workflow

1. User enters a claim.
2. VerifAI searches trusted sources using Google Serper API.
3. Relevant content is extracted.
4. The extracted information is sent to the Hugging Face LLM.
5. The AI analyzes the claim.
6. The system displays:
   - Assessment (TRUE/FALSE)
   - Confidence Score
   - AI Reasoning
   - Verification Sources

---

# 🌐 Trusted Sources

- Wikipedia
- Reuters
- BBC
- AP News
- The Hindu
- India Times
- Al Jazeera

---

# 📌 Sample Claims

### TRUE

- The Eiffel Tower is located in Paris.
- Water boils at 100°C at sea level.
- The capital of India is New Delhi.

### FALSE

- The Moon is made of cheese.
- India has 100 states.
- Humans have three hearts.

---

# 🔮 Future Improvements

- User authentication
- User verification history
- PDF report generation
- Multi-language support
- Source credibility ranking
- Real-time news verification
- Browser extension
- Voice-based fact checking
- Image and video misinformation detection
- Deployment on AWS, Azure, or Render

---

# 👩‍💻 Author

**Puli Kavya Sree**

B.Tech Computer Science Engineering

VIT Vellore

---

# 📜 License

This project is developed for academic and educational purposes.