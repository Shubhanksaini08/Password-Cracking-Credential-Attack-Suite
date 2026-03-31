console.log("Cyber Dashboard Loaded 🚀");
let progress = 0;
let logBox = document.getElementById("attack-log");

function simulateAttack() {
    let interval = setInterval(() => {
        if (progress >= 100) {
            clearInterval(interval);
            log("✔ Password cracked successfully!");
        } else {
            progress += 5;
            document.getElementById("progress-bar").style.width = progress + "%";
            log("Trying combination... " + progress + "%");
        }
    }, 200);
}

function log(message) {
    let p = document.createElement("p");
    p.textContent = message;
    logBox.appendChild(p);
    logBox.scrollTop = logBox.scrollHeight;
}

// Trigger animation when form is submitted
document.querySelector("form").addEventListener("submit", () => {
    progress = 0;
    logBox.innerHTML = "";
    simulateAttack();
});