🤖 AI Chatbot (Django + Groq API)

This project is a Django web application that provides an AI-powered chatbot using the Groq API. It includes user authentication (login, register, logout), chat history management, and a simple web interface for interaction.

🚀 Features

🔐 User Authentication – Login, Register, and Logout functionality.

💬 Chatbot – AI-powered conversation system via Groq API.

🗂️ Chat History – Stores past conversations in the database.

⚡ Django Admin Panel – Manage chat records (Chat model registered in admin.py).

🛠️ Modular Django App – Organized with apps, views, models, and URLs.

📂 Project Structure

.env → Stores Groq API Key securely
.

admin.py → Registers the Chat model in Django Admin
.

apps.py → Defines the chatbot app configuration
.

urls.py → Routes for chatbot, login, register, and logout
.

models.py → Defines Chat model (not uploaded here, but referenced).

views.py → Handles chatbot logic and authentication (not uploaded here, but connected via urls.py).

🛠️ Technologies Used

Backend: Django (Python)

Frontend: Django Templates (HTML, CSS, JS)

Database: SQLite (default) or any Django-supported DB

AI API: Groq API
 for chatbot responses

▶️ How to Run Locally

Clone the repo:

git clone https://github.com/your-username/django-chatbot.git
cd django-chatbot


Create and activate a virtual environment:

python -m venv venv
source venv/bin/activate  # on Linux/Mac
venv\Scripts\activate     # on Windows


Install dependencies:
pip install -r requirements.txt
Set up environment variables in .env:
GROQ_API_KEY=your_api_key_here

Apply migrations:
python manage.py migrate

Run the server:
python manage.py runserver

Open the app in browser:
http://127.0.0.1:8000/

🔮 Future Enhancements

Add user-specific chat history views.

Enhance chatbot with contextual memory.

Deploy on cloud (Heroku, Vercel, or AWS).

Add real-time chat with WebSockets.
