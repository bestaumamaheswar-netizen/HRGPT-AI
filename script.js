const chatBox = document.getElementById("chatBox");

function addMessage(message, sender) {
    const div = document.createElement("div");

    div.classList.add("message");
    div.classList.add(sender);

    div.innerText = message;

    chatBox.appendChild(div);

    chatBox.scrollTop = chatBox.scrollHeight;
}

async function startInterview() {

    addMessage("Starting HR Interview...", "user");

    const response = await fetch("/start", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({})
    });

    const data = await response.json();

    if (data.error) {
        addMessage("Error: " + data.error, "ai");
    } else {
        addMessage(data.reply, "ai");
    }
}

async function sendMessage() {

    const input = document.getElementById("userInput");

    const message = input.value;

    if (message.trim() === "") return;

    addMessage(message, "user");

    input.value = "";

    const response = await fetch("/ask", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            answer: message
        })
    });

    const data = await response.json();

    addMessage(data.reply, "ai");
}

