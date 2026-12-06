# 🤖 AI Code Generator

An AI-powered coding assistant built using Python, Streamlit, and Google Gemini API. It helps developers generate code, explain programming concepts, debug errors, and improve coding productivity.

## 🚀 Features

- AI-powered code generation
- Explain programming concepts
- Help debug Python code
- Multiple chat conversations
- Persistent chat history using JSON
- Download chat history as a TXT file
- Clear current conversation
- Interactive example prompts
- Dark-themed user interface
- User-friendly API error handling

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google Gen AI SDK
- Python-dotenv
- JSON

## 📁 Project Structure

```text

AI-Code-Generator/
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── generator.py
│   │   └── main.py
│   ├── __init__.py
│   ├── chatbot.py
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── app.py
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sathishreddy1204/AI-Code-Generator.git
cd AI-Code-Generator
```

### 2. Create a virtual environment

```bash
python -m venv chatbot
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\chatbot\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install streamlit google-genai python-dotenv
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from Google AI Studio.

### 6. Run the application

```bash
streamlit run frontend/app.py
```

The application will open in your browser.

## 🔐 Security

- API keys are stored in environment variables.
- Never upload your `.env` file to GitHub.
- Keep API credentials private.

## 👨‍💻 Author

Developed as a Python and Generative AI project.