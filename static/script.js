const chatBox = document.getElementById("chatBox");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");
const clearBtn = document.getElementById("clearBtn");


function addMessage(message, sender) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message");

    if (sender === "user") {

        messageDiv.classList.add("user-message");

        messageDiv.innerHTML = `
            <div class="avatar">👤</div>

            <div class="message-content">
                <strong>You</strong>
                <p>${escapeHtml(message)}</p>
            </div>
        `;

    } else {

        messageDiv.classList.add("bot-message");

        messageDiv.innerHTML = `
            <div class="avatar">🤖</div>

            <div class="message-content">
                <strong>AI Assistant</strong>
                <p>${escapeHtml(message)}</p>
            </div>
        `;
    }

    chatBox.appendChild(messageDiv);

    chatBox.scrollTop = chatBox.scrollHeight;
}


function escapeHtml(text) {

    const div = document.createElement("div");

    div.textContent = text;

    return div.innerHTML;
}


async function sendMessage() {

    const message = messageInput.value.trim();

    if (!message) {
        return;
    }


    addMessage(message, "user");

    messageInput.value = "";

    sendBtn.disabled = true;

    sendBtn.textContent = "Thinking...";


    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });


        const data = await response.json();

        addMessage(data.reply, "bot");


    } catch (error) {

        addMessage(
            "Unable to connect to the server. Please try again.",
            "bot"
        );

    }


    sendBtn.disabled = false;

    sendBtn.textContent = "Send";

    messageInput.focus();
}


function sendSuggestion(message) {

    messageInput.value = message;

    sendMessage();
}


sendBtn.addEventListener("click", sendMessage);


messageInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {

        sendMessage();

    }

});


clearBtn.addEventListener("click", function() {

    chatBox.innerHTML = `
        <div class="message bot-message">

            <div class="avatar">
                🤖
            </div>

            <div class="message-content">

                <strong>AI Assistant</strong>

                <p>
                    Chat cleared. How can I help you?
                </p>

            </div>

        </div>
    `;

});