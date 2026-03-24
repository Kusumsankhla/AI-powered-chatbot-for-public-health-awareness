function appendMessage(sender, text) {
  const chatBox = document.getElementById("chat-box");
  const msgDiv = document.createElement("div");
  msgDiv.className = sender;
  msgDiv.textContent = text;
  chatBox.appendChild(msgDiv);
  chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
  const inputEl = document.getElementById("user-input");
  const message = inputEl.value.trim();
  if (!message) return;
  appendMessage("user", "You: " + message);
  inputEl.value = "";

  const resp = await fetch("/chat", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({message})
  });

  const data = await resp.json();
  appendMessage("bot", "Bot: " + data.reply);
}
