const chatWindow = document.getElementById("chatWindow");
const messageInput = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");

// Add event listeners for send button and Enter key
sendButton.addEventListener("click", sendMessage);
messageInput.addEventListener("keydown", (event) => {
  if (event.key === "Enter") {
    event.preventDefault();
    sendMessage();
  }
});

function buildMessage(text, sender) {
  const message = document.createElement("div");
  message.classList.add("message", sender);

  const messageText = document.createElement("p");
  messageText.textContent = text;
  message.appendChild(messageText);

  const timestamp = document.createElement("time");
  timestamp.textContent = new Date().toLocaleTimeString([], {
    hour: "2-digit",
    minute: "2-digit",
  });
  message.appendChild(timestamp);

  return message;
}

function showTypingIndicator() {
  const indicator = document.createElement("div");
  indicator.classList.add("message", "bot");
  indicator.id = "typingIndicator";

  const text = document.createElement("p");
  text.textContent = "Bot is typing";

  const dots = document.createElement("span");
  dots.style.display = "inline-flex";
  dots.style.alignItems = "center";
  dots.style.marginLeft = "8px";
  dots.innerHTML = `<span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span>`;

  text.appendChild(dots);
  indicator.appendChild(text);
  chatWindow.appendChild(indicator);
  scrollChat();
}

function hideTypingIndicator() {
  const indicator = document.getElementById("typingIndicator");
  if (indicator) {
    indicator.remove();
  }
}

function scrollChat() {
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

function displayBotMessage(text) {
  hideTypingIndicator();
  const message = buildMessage(text, "bot");
  chatWindow.appendChild(message);
  scrollChat();
}

function displayUserMessage(text) {
  const message = buildMessage(text, "user");
  chatWindow.appendChild(message);
  scrollChat();
}

function sendMessage() {
  const message = messageInput.value.trim();
  if (!message) {
    alert("Please type a message before sending.");
    return;
  }

  displayUserMessage(message);
  messageInput.value = "";
  messageInput.focus();

  showTypingIndicator();

  fetch("/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ message }),
  })
    .then((response) => {
      if (!response.ok) {
        throw new Error("Server error");
      }
      return response.json();
    })
    .then((data) => {
      const reply = data.reply || "Sorry, I couldn't understand that.";
      displayBotMessage(reply);
    })
    .catch((error) => {
      hideTypingIndicator();
      displayBotMessage("Oops! There was a problem connecting to the server.");
      console.error(error);
    });
}

window.addEventListener("load", () => {
  messageInput.focus();
});
