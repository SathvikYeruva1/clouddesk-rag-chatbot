const form = document.getElementById("chat-form");
const input = document.getElementById("chat-input");
const messages = document.getElementById("chat-messages");
const sendBtn = document.getElementById("send-btn");

// simple per-tab session id so the backend can keep short conversation history
const sessionId = Math.random().toString(36).slice(2);

function addMessage(text, sender) {
  const el = document.createElement("div");
  el.className = `message ${sender}`;
  el.textContent = text;
  messages.appendChild(el);
  messages.scrollTop = messages.scrollHeight;
  return el;
}

async function sendMessage(question) {
  addMessage(question, "user");
  input.value = "";
  sendBtn.disabled = true;

  const typingEl = addMessage("Thinking...", "typing");

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: question, session_id: sessionId }),
    });
    const data = await res.json();
    typingEl.remove();
    addMessage(data.answer || "No response received.", "bot");
  } catch (err) {
    typingEl.remove();
    addMessage("Network error — is the backend running?", "bot");
  } finally {
    sendBtn.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  const question = input.value.trim();
  if (!question) return;
  sendMessage(question);
});
