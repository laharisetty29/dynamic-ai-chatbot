# 🤖 Dynamic AI Chatbot (GPT/Gemini-Powered)

A full-stack conversational AI chatbot built with **Python, Flask, and Google Gemini API**. The application provides intelligent and context-aware conversations with **contextual memory, sentiment analysis, and a live analytics dashboard** for monitoring chatbot interactions and conversation insights.

---

## 🚀 Features

- 💬 **AI-Powered Conversations** – Generate intelligent and dynamic responses using the Google Gemini API.
- 🧠 **Contextual Memory** – Maintains conversation context to provide relevant and meaningful responses based on previous interactions.
- 😊 **Sentiment Analysis** – Analyzes user messages to identify sentiment and understand the emotional context of conversations.
- 📊 **Live Analytics Dashboard** – Provides insights and visual analytics for chatbot interactions and conversation activity.
- ⚡ **Flask Backend** – Uses Flask to handle backend operations, chatbot requests, and AI API integration.
- 🌐 **Interactive Chat Interface** – Provides a simple and user-friendly interface for real-time conversations.
- 🔐 **Secure API Configuration** – Uses environment variables to manage API credentials and sensitive configuration.
- 📱 **Responsive User Experience** – Designed to provide a smooth chatbot experience across different screen sizes.

---

## 🛠️ Tech Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask

### AI & NLP
- Google Gemini API
- Contextual Conversation Memory
- Sentiment Analysis

### Tools & Technologies
- Git
- GitHub
- Python Virtual Environment
- Environment Variables
- REST API Integration

---

## 📂 Project Structure

```text
dynamic-ai-chatbot/
│
├── static/              # Frontend static files, CSS, JavaScript and assets
│
├── .env.example         # Environment variable template
├── .gitignore           # Git ignored files configuration
├── README.md            # Project documentation
├── requirements.txt     # Python dependencies
├── run.py               # Application entry point
└── server.py            # Flask backend and chatbot logic
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/laharisetty29/dynamic-ai-chatbot.git
cd dynamic-ai-chatbot
```

### 2. Create a Virtual Environment

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory based on the provided `.env.example` file.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

> **Important:** Never upload or commit your actual API key to GitHub. Keep sensitive credentials inside the `.env` file and make sure it is included in `.gitignore`.

### 5. Run the Application

Start the application using:

```bash
python run.py
```

Or, if required:

```bash
python server.py
```

After starting the application, open the local URL provided by Flask in your web browser.

---

## 🧠 How It Works

The Dynamic AI Chatbot follows this workflow:

```text
User
  │
  ▼
Chat Interface
  │
  ▼
Flask Backend
  │
  ├──► Conversation Context
  │
  ├──► Sentiment Analysis
  │
  ▼
Google Gemini API
  │
  ▼
AI-Generated Response
  │
  ▼
Chat Interface
  │
  ▼
Analytics Dashboard
```

### Conversation Flow

1. The user enters a message through the chatbot interface.
2. The frontend sends the user's message to the Flask backend.
3. The backend processes the incoming request.
4. Previous conversation context is considered to maintain contextual memory.
5. The user's message is analyzed for sentiment.
6. The request is sent to the Google Gemini API.
7. Gemini generates an intelligent and context-aware response.
8. The generated response is returned to the chatbot interface.
9. Conversation information is used to provide insights through the analytics dashboard.

---

## 📊 Analytics Dashboard

The chatbot includes a live analytics dashboard designed to provide insights into chatbot usage and conversation patterns.

The dashboard can be used to monitor:

- Chatbot interaction activity
- Conversation trends
- User message patterns
- Sentiment insights
- Overall chatbot usage

These analytics can help understand user interactions and evaluate the chatbot experience.

---

## 🧠 Contextual Memory

The chatbot uses contextual memory to maintain the flow of conversations.

Instead of treating every message as an isolated query, the application uses previous conversation context to help the AI understand follow-up questions and provide more relevant responses.

Example:

```text
User: What is Python?

AI: Python is a high-level programming language...

User: What are its main advantages?

AI: Python's main advantages include simplicity, readability,
large libraries, and extensive community support.
```

The chatbot can use previous conversation context to understand what the user is referring to.

---

## 😊 Sentiment Analysis

The application includes sentiment analysis to identify the emotional tone of user messages.

This can help categorize conversations based on sentiment, such as:

- Positive
- Neutral
- Negative

Sentiment insights can be useful for understanding user experience and improving chatbot interactions.

---

## 🔒 Security

The application follows basic security practices for managing sensitive configuration:

- API keys are stored using environment variables.
- Sensitive `.env` files should not be committed to GitHub.
- `.gitignore` is used to exclude sensitive and unnecessary files.
- `.env.example` is provided as a template for required environment variables.

---

## 🔮 Future Enhancements

- 🔐 User authentication and authorization
- 💾 Persistent database storage for conversations
- 🗂️ Personalized chat history
- 🤖 Support for multiple AI models and providers
- 🎙️ Voice input and speech recognition
- 🔊 Text-to-speech AI responses
- 📚 Retrieval-Augmented Generation (RAG)
- 📄 Document-based question answering
- ⚡ Streaming AI responses
- ☁️ Cloud deployment
- 📈 Advanced analytics and reporting
- 🧠 Improved long-term conversational memory

---

## 🎯 Use Cases

The Dynamic AI Chatbot can be used for:

- AI-powered customer support
- Personal AI assistants
- Interactive FAQ systems
- Educational chat applications
- Conversational web applications
- AI and NLP experimentation
- User sentiment and feedback analysis

---

## 📸 Screenshots

Add screenshots of your chatbot interface and analytics dashboard here.

```markdown
![Chatbot Interface](screenshots/chatbot.png)

![Analytics Dashboard](screenshots/dashboard.png)
```

---

## 👩‍💻 Author

**Lahari Gadamsetty**

GitHub: https://github.com/laharisetty29

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub!

---

## 📄 License

This project is developed for educational and demonstration purposes.
