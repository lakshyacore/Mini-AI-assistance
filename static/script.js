const chatForm = document.getElementById("chat-form");
const messageInput = document.getElementById("message-input");
const chatMessages = document.getElementById("chat-messages");
const sendButton = document.getElementById("send-btn");
const newChatButton = document.getElementById("new-chat-btn");
const welcomeScreen = document.getElementById("welcome-screen");

// Add a message to the chat
function addMessage(text, sender) {
    const messageElement = document.createElement("div");

    messageElement.classList.add("message");

    if (sender === "user") {
        messageElement.classList.add("user-message");
    } else {
        messageElement.classList.add("ai-message");
    }

    messageElement.textContent = text;

    chatMessages.appendChild(messageElement);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return messageElement;
}

// Show loading indicator
function showLoading() {
    const loadingElement = document.createElement("div");

    loadingElement.classList.add("loading-message");
    loadingElement.textContent = "Mini AI is thinking...";

    chatMessages.appendChild(loadingElement);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return loadingElement;
}

// Send message to Flask backend
async function sendMessage(message) {
    if (!message.trim()) return;

    welcomeScreen.style.display = "none";

    addMessage(message, "user");

    messageInput.value = "";
    messageInput.style.height = "auto";

    sendButton.disabled = true;
    messageInput.disabled = true;

    const loadingElement = showLoading();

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

        loadingElement.remove();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        addMessage(data.reply, "ai");

    } catch (error) {
        loadingElement.remove();

        addMessage(
            "Error: " + error.message,
            "ai"
        );

    } finally {
        sendButton.disabled = false;
        messageInput.disabled = false;
        messageInput.focus();
    }
}

// Handle form submission
chatForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (message) {
        sendMessage(message);
    }
});

// Send message when Enter is pressed
messageInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        chatForm.requestSubmit();
    }
});

// Automatically expand textarea
messageInput.addEventListener("input", function() {
    this.style.height = "auto";
    this.style.height = Math.min(this.scrollHeight, 150) + "px";
});

// Handle suggestion buttons
document.querySelectorAll(".suggestion-btn").forEach(button => {
    button.addEventListener("click", function() {
        sendMessage(this.dataset.message);
    });
});


// Start a new chat
newChatButton.addEventListener("click", function() {
    chatMessages.innerHTML = "";

    chatMessages.appendChild(welcomeScreen);
    welcomeScreen.style.display = "block";

    messageInput.value = "";
    messageInput.style.height = "auto";
    messageInput.focus();
});
