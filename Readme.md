#  Simple Chatbot using FastAPI & TensorFlow

This project is an AI-powered chatbot built with Python, TensorFlow, NLTK, and FastAPI.  
It uses a trained neural network model and Natural Language Processing (NLP) to
understand user input and respond based on predefined intents.


✨ Features

- FastAPI backend (fast & modern)
- Trained TensorFlow neural network
- NLP with lemmatization and tokenization
- Dark-themed glowing web UI
- Real-time chat interaction
- Easy to extend (voice, React, deployment)

 📁 Project Structure

SyntecxHub_Chatbot/
│
├── main.py
├── chatbot_utils.py
├── train_chatbot.py
├── intents.json
├── model.h5
├── words.pkl
├── classes.pkl
│
├── templates/
│ └── index.html


---

## ⚙️ Installation

### 1️⃣ Create virtual environment
```bash
python -m venv .venv
.venv\Scripts\activate

Install Dependencies
pip install fastapi uvicorn
Train model
python train_chatbot.py

Run the app
uvicorn main:app --reload