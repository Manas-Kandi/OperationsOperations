const $ = (id) => document.getElementById(id);

async function loadHealth() {
  const health = $("health");
  try {
    const response = await fetch("/api/health");
    const data = await response.json();
    health.textContent = JSON.stringify(data, null, 2);
  } catch (error) {
    health.textContent = `Unable to load health: ${error.message}`;
  }
}

async function triage() {
  const text = $("text").value.trim();
  const context = $("context").value.trim();
  const status = $("status");
  const result = $("result");

  if (!text) {
    status.textContent = "Enter text first";
    status.style.color = "#fb7185";
    return;
  }

  status.textContent = "Thinking...";
  status.style.color = "#9fb0cf";

  try {
    const response = await fetch("/api/triage", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ text, context: context || null }),
    });

    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.detail || "Request failed");
    }

    result.textContent = JSON.stringify(data, null, 2);
    status.textContent = "Done";
    status.style.color = "#7dd3fc";
  } catch (error) {
    result.textContent = `Error: ${error.message}`;
    status.textContent = "Failed";
    status.style.color = "#fb7185";
  }
}

$("triageBtn").addEventListener("click", triage);
loadHealth();

