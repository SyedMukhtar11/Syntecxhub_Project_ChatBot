from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from train_chatbot import predict_class, get_response

app = FastAPI(title="FastAPI Chatbot")

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>AI Web Chatbot</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            height: 100vh;
            background: radial-gradient(circle at top, #0f2027, #000);
            font-family: 'Segoe UI', sans-serif;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #fff;
        }

        #chatbox {
            width: 420px;
            height: 600px;
            background: rgba(15, 15, 25, 0.95);
            border-radius: 15px;
            box-shadow:
                0 0 20px rgba(0, 255, 255, 0.3),
                0 0 40px rgba(0, 255, 255, 0.15);
            display: flex;
            flex-direction: column;
            overflow: hidden;
        }

        header {
            padding: 15px;
            text-align: center;
            background: linear-gradient(90deg, #00f2ff, #7f00ff);
            font-weight: bold;
            letter-spacing: 1px;
        }

        #messages {
            flex: 1;
            padding: 15px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 10px;
        }

        .msg {
            max-width: 80%;
            padding: 10px 14px;
            border-radius: 12px;
            animation: fadeIn 0.3s ease-in-out;
        }

        .user {
            align-self: flex-end;
            background: linear-gradient(135deg, #00f2ff, #0072ff);
            box-shadow: 0 0 10px rgba(0, 242, 255, 0.6);
        }

        .bot {
            align-self: flex-start;
            background: #1c1f2b;
            border: 1px solid #2d2f4a;
            box-shadow: 0 0 10px rgba(127, 0, 255, 0.4);
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(5px); }
            to { opacity: 1; transform: translateY(0); }
        }

        footer {
            display: flex;
            padding: 10px;
            background: #0b0d15;
        }

        input {
            flex: 1;
            padding: 10px;
            border-radius: 8px;
            border: none;
            outline: none;
            background: #1a1c2c;
            color: #fff;
        }

        button {
            margin-left: 10px;
            padding: 10px 16px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            background: linear-gradient(135deg, #7f00ff, #00f2ff);
            color: white;
            font-weight: bold;
            box-shadow: 0 0 10px rgba(127, 0, 255, 0.6);
            transition: transform 0.2s ease;
        }

        button:hover {
            transform: scale(1.05);
        }

        button:active {
            transform: scale(0.95);
        }
    </style>
</head>
<body>

<div id="chatbox">
    <header>🤖 AI CHATBOT</header>

    <div id="messages"></div>

    <footer>
        <input id="userInput" placeholder="Type your message..." autocomplete="off">
        <button onclick="sendMessage()">Send</button>
    </footer>
</div>

<script>
function addMessage(text, sender) {
    const messages = document.getElementById("messages");
    const msg = document.createElement("div");
    msg.className = "msg " + sender;
    msg.innerText = text;
    messages.appendChild(msg);
    messages.scrollTop = messages.scrollHeight;
}

function sendMessage() {
    const input = document.getElementById("userInput");
    const message = input.value.trim();
    if (!message) return;

    addMessage(message, "user");
    input.value = "";

    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message })
    })
    .then(res => res.json())
    .then(data => {
        addMessage(data.reply, "bot");
    });
}

// Send message on Enter key
document.getElementById("userInput").addEventListener("keypress", function(e) {
    if (e.key === "Enter") sendMessage();
});
</script>

</body>
</html>

    """

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    intents = predict_class(request.message)
    response = get_response(intents)
    return {"reply": response}
