# 🧠 MindChat — AI Chatbot with Memory

A full-stack AI chatbot built with **Django** and the **OpenAI API** that remembers your entire conversation history. Built as a portfolio project to demonstrate LLM API integration, REST API design, and Django full-stack development.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square)
![Django](https://img.shields.io/badge/Django-4.2-green?style=flat-square)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-orange?style=flat-square)

---

## ✨ Features

- 💬 **Real-time AI chat** powered by OpenAI GPT-3.5 Turbo
- 🧠 **Persistent memory** — full conversation history sent to the LLM on every message
- 📂 **Multiple sessions** — create and switch between separate conversations
- 💾 **Database storage** — all messages saved in SQLite via Django ORM
- 🗑️ **Session management** — create, load, and delete chats
- 🎨 **Beautiful dark UI** — responsive and modern interface
- 🔌 **REST API backend** — clean JSON endpoints for all operations

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend Framework | Django 4.2 |
| LLM API | OpenAI GPT-3.5 Turbo |
| Database | SQLite (easily swappable to PostgreSQL) |
| Frontend | Vanilla JS + CSS (no framework needed) |
| API Style | RESTful JSON endpoints |

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Durga2002-bcet/mindchat.git
cd mindchat
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

### 5. Run migrations
```bash
python manage.py migrate
```

### 6. Start the server
```bash
python manage.py runserver
```

Visit **http://localhost:8000** 🎉

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Main chat UI |
| POST | `/api/new-session/` | Create new chat session |
| GET | `/api/sessions/` | List all sessions |
| GET | `/api/session/<id>/messages/` | Get session messages |
| POST | `/api/chat/` | Send message & get AI reply |
| DELETE | `/api/session/<id>/delete/` | Delete a session |

### Example API Request
```json
POST /api/chat/
{
  "message": "What is Django?",
  "session_id": "abc-123"
}
```

### Example Response
```json
{
  "reply": "Django is a high-level Python web framework...",
  "session_id": "abc-123",
  "session_title": "What is Django?"
}
```

---

## 🧠 How Memory Works

Every time you send a message, the app:
1. Saves your message to the database
2. Fetches the **full conversation history** from the DB
3. Sends the complete history to OpenAI (as `messages` array)
4. Saves the AI reply back to the database

This means the AI truly remembers everything said in a session.

---

## 📁 Project Structure

```
mindchat/
├── ai_chatbot/          # Django project settings
│   ├── settings.py
│   └── urls.py
├── chatbot/             # Main app
│   ├── models.py        # ChatSession & Message models
│   ├── views.py         # API views + OpenAI integration
│   └── urls.py          # URL routing
├── templates/chatbot/
│   └── index.html       # Full chat UI
├── requirements.txt
├── .env.example
└── manage.py
```

---

## 👨‍💻 Author

**Durga Prasanna Mohanty**
- GitHub: [@Durga2002-bcet](https://github.com/Durga2002-bcet)
- LinkedIn: [durga-prasanna-mohanty](https://linkedin.com/in/durga-prasanna-mohanty-aa13b9239)
