import json
import os
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from openai import OpenAI
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import os

load_dotenv()


app = FastAPI(title="Social Post Ideas API", version="2.0.0")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """You are a senior social media strategist for small and midsize businesses.
Your job is to generate exactly three practical, brand-relevant social media post ideas.

Rules:
- Tailor the ideas to the business name and business type.
- Make each idea distinct in angle and content.
- Ideas should be specific enough that a marketer could turn them into a post immediately.
- Keep each idea to one sentence.
- Avoid hashtags, emojis, and generic filler.
- Return valid JSON only in this exact shape:
  {"ideas": ["idea 1", "idea 2", "idea 3"]}
- Do not include markdown fences or any extra commentary.
"""


class GenerateIdeasRequest(BaseModel):
    business_name: str = Field(..., min_length=1, examples=["Luna Cafe"])
    business_type: str = Field(..., min_length=1, examples=["coffee shop"])


class GenerateIdeasResponse(BaseModel):
    ideas: List[str] = Field(..., min_length=3, max_length=3)


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    return """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Social Post Ideas Generator</title>
  <style>
    :root {
      --bg1: #0f172a;
      --bg2: #111827;
      --card: rgba(255,255,255,0.08);
      --border: rgba(255,255,255,0.14);
      --text: #e5e7eb;
      --muted: #94a3b8;
      --accent: #7c3aed;
      --accent2: #06b6d4;
      --success: #10b981;
      --error: #ef4444;
      --shadow: 0 20px 45px rgba(0,0,0,0.35);
      --radius: 22px;
    }

    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, Arial, sans-serif;
      color: var(--text);
      background:
        radial-gradient(circle at top left, rgba(124,58,237,0.25), transparent 30%),
        radial-gradient(circle at top right, rgba(6,182,212,0.18), transparent 28%),
        linear-gradient(135deg, var(--bg1), var(--bg2));
      display: grid;
      place-items: center;
      padding: 28px;
    }

    .shell {
      width: min(1100px, 100%);
      display: grid;
      grid-template-columns: 1.05fr 0.95fr;
      gap: 22px;
      align-items: stretch;
    }

    .panel {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      backdrop-filter: blur(14px);
      box-shadow: var(--shadow);
    }

    .left {
      padding: 34px;
      position: relative;
      overflow: hidden;
    }

    .left::after {
      content: "";
      position: absolute;
      right: -70px;
      top: -70px;
      width: 190px;
      height: 190px;
      background: radial-gradient(circle, rgba(124,58,237,0.35), transparent 65%);
      pointer-events: none;
    }

    .badge {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 12px;
      border-radius: 999px;
      background: rgba(255,255,255,0.06);
      border: 1px solid rgba(255,255,255,0.1);
      color: #c4b5fd;
      font-size: 13px;
      margin-bottom: 16px;
    }

    h1 {
      margin: 0 0 12px;
      font-size: clamp(32px, 5vw, 54px);
      line-height: 1.02;
      letter-spacing: -0.03em;
    }

    .subtext {
      margin: 0 0 28px;
      color: var(--muted);
      font-size: 16px;
      line-height: 1.6;
      max-width: 60ch;
    }

    form {
      display: grid;
      gap: 16px;
    }

    .field {
      display: grid;
      gap: 8px;
    }

    label {
      font-size: 14px;
      color: #cbd5e1;
    }

    input {
      width: 100%;
      padding: 16px 18px;
      border-radius: 16px;
      border: 1px solid rgba(255,255,255,0.1);
      background: rgba(15,23,42,0.55);
      color: var(--text);
      font-size: 16px;
      outline: none;
      transition: border-color 0.2s, transform 0.2s, box-shadow 0.2s;
    }

    input:focus {
      border-color: rgba(34,211,238,0.55);
      box-shadow: 0 0 0 4px rgba(34,211,238,0.12);
      transform: translateY(-1px);
    }

    .actions {
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
      margin-top: 8px;
    }

    button {
      border: 0;
      cursor: pointer;
      padding: 14px 18px;
      border-radius: 16px;
      font-size: 15px;
      font-weight: 700;
      transition: transform 0.2s ease, opacity 0.2s ease, box-shadow 0.2s ease;
    }

    .primary {
      color: white;
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      box-shadow: 0 12px 25px rgba(124,58,237,0.28);
    }

    .secondary {
      color: var(--text);
      background: rgba(255,255,255,0.08);
      border: 1px solid rgba(255,255,255,0.1);
    }

    button:hover { transform: translateY(-1px); }
    button:disabled { opacity: 0.6; cursor: not-allowed; transform: none; }

    .helper {
      margin-top: 14px;
      color: var(--muted);
      font-size: 13px;
    }

    .right {
      padding: 26px;
      display: grid;
      gap: 16px;
      align-content: start;
    }

    .result-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
    }

    .result-header h2 {
      margin: 0;
      font-size: 24px;
    }

    .status {
      font-size: 13px;
      padding: 8px 12px;
      border-radius: 999px;
      background: rgba(255,255,255,0.06);
      color: var(--muted);
      border: 1px solid rgba(255,255,255,0.08);
    }

    .ideas {
      display: grid;
      gap: 14px;
      min-height: 360px;
    }

    .idea-card, .placeholder, .message-box {
      border-radius: 18px;
      border: 1px solid rgba(255,255,255,0.1);
      background: rgba(15,23,42,0.5);
      padding: 18px;
    }

    .idea-card {
      display: grid;
      grid-template-columns: 42px 1fr;
      gap: 14px;
      align-items: start;
    }

    .idea-num {
      width: 42px;
      height: 42px;
      border-radius: 14px;
      display: grid;
      place-items: center;
      font-weight: 800;
      background: linear-gradient(135deg, rgba(124,58,237,0.25), rgba(6,182,212,0.25));
      border: 1px solid rgba(255,255,255,0.1);
      color: #ddd6fe;
    }

    .idea-text {
      line-height: 1.6;
      color: #e2e8f0;
      font-size: 15px;
    }

    .placeholder {
      display: grid;
      place-items: center;
      color: var(--muted);
      text-align: center;
      line-height: 1.7;
    }

    .message-box.success {
      border-color: rgba(16,185,129,0.25);
      color: #d1fae5;
      background: rgba(16,185,129,0.08);
    }

    .message-box.error {
      border-color: rgba(239,68,68,0.25);
      color: #fee2e2;
      background: rgba(239,68,68,0.08);
    }

    .footer-note {
      color: var(--muted);
      font-size: 13px;
      line-height: 1.6;
    }

    .quick-fill {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      margin-top: 6px;
    }

    .chip {
      border: 1px solid rgba(255,255,255,0.1);
      background: rgba(255,255,255,0.05);
      color: #cbd5e1;
      padding: 8px 12px;
      border-radius: 999px;
      font-size: 13px;
      cursor: pointer;
    }

    .chip:hover {
      background: rgba(255,255,255,0.09);
    }

    @media (max-width: 900px) {
      .shell { grid-template-columns: 1fr; }
      .ideas { min-height: 240px; }
      .left, .right { padding: 22px; }
    }
  </style>
</head>
<body>
  <div class="shell">
    <section class="panel left">
      <div class="badge">FastAPI + OpenAI · Better UI</div>
      <h1>Generate social post ideas in seconds</h1>
      <p class="subtext">
        Enter a business name and business type to instantly generate three practical social media post ideas.
        This UI calls your <code>/generate-ideas</code> endpoint directly.
      </p>

      <form id="ideaForm">
        <div class="field">
          <label for="business_name">Business name</label>
          <input id="business_name" name="business_name" placeholder="Luna Cafe" required />
        </div>

        <div class="field">
          <label for="business_type">Business type</label>
          <input id="business_type" name="business_type" placeholder="Coffee shop" required />
        </div>

        <div class="quick-fill">
          <button type="button" class="chip" onclick="fillExample('Luna Cafe', 'coffee shop')">Coffee shop</button>
          <button type="button" class="chip" onclick="fillExample('Glow Dental', 'dental clinic')">Dental clinic</button>
          <button type="button" class="chip" onclick="fillExample('Bloom & Co', 'florist')">Florist</button>
          <button type="button" class="chip" onclick="fillExample('PeakFit Studio', 'fitness studio')">Fitness studio</button>
        </div>

        <div class="actions">
          <button id="submitBtn" class="primary" type="submit">Generate ideas</button>
          <button class="secondary" type="button" onclick="resetUI()">Clear</button>
        </div>
      </form>

    </section>

    <section class="panel right">
      <div class="result-header">
        <h2>Your ideas</h2>
        <div id="status" class="status">Waiting for input</div>
      </div>

      <div id="messages"></div>
      <div id="ideas" class="ideas">
        <div class="placeholder">
          <div>
            <strong>No ideas yet.</strong><br />
            Fill the form and click <em>Generate ideas</em> to see the response here.
          </div>
        </div>
      </div>

  
    </section>
  </div>

  <script>
    const form = document.getElementById('ideaForm');
    const ideasEl = document.getElementById('ideas');
    const statusEl = document.getElementById('status');
    const messagesEl = document.getElementById('messages');
    const submitBtn = document.getElementById('submitBtn');

    function fillExample(name, type) {
      document.getElementById('business_name').value = name;
      document.getElementById('business_type').value = type;
    }

    function setStatus(text) {
      statusEl.textContent = text;
    }

    function showMessage(text, kind) {
      messagesEl.innerHTML = `<div class="message-box ${kind}">${text}</div>`;
    }

    function clearMessage() {
      messagesEl.innerHTML = '';
    }

    function renderIdeas(ideas) {
      ideasEl.innerHTML = ideas.map((idea, idx) => `
        <div class="idea-card">
          <div class="idea-num">${idx + 1}</div>
          <div class="idea-text">${idea}</div>
        </div>
      `).join('');
    }

    function resetUI() {
      form.reset();
      clearMessage();
      setStatus('Waiting for input');
      ideasEl.innerHTML = `
        <div class="placeholder">
          <div>
            <strong>No ideas yet.</strong><br />
            Fill the form and click <em>Generate ideas</em> to see the response here.
          </div>
        </div>`;
    }

    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      clearMessage();

      const business_name = document.getElementById('business_name').value.trim();
      const business_type = document.getElementById('business_type').value.trim();

      if (!business_name || !business_type) {
        showMessage('Please enter both the business name and business type.', 'error');
        setStatus('Validation error');
        return;
      }

      submitBtn.disabled = true;
      submitBtn.textContent = 'Generating...';
      setStatus('Calling API...');
      ideasEl.innerHTML = `
        <div class="placeholder">
          <div>
            <strong>Generating ideas...</strong><br />
            Your request is being sent to <code>/generate-ideas</code>.
          </div>
        </div>`;

      try {
        const response = await fetch('/generate-ideas', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ business_name, business_type })
        });

        const data = await response.json();

        if (!response.ok) {
          const detail = typeof data.detail === 'string' ? data.detail : 'Request failed.';
          throw new Error(detail);
        }

        renderIdeas(data.ideas || []);
        showMessage('Ideas generated successfully.', 'success');
        setStatus('Done');
      } catch (error) {
        ideasEl.innerHTML = `
          <div class="placeholder">
            <div>
              <strong>No result returned.</strong><br />
              Check the error message above and verify your API key if needed.
            </div>
          </div>`;
        showMessage(error.message || 'Something went wrong.', 'error');
        setStatus('Failed');
      } finally {
        submitBtn.disabled = false;
        submitBtn.textContent = 'Generate ideas';
      }
    });
  </script>
</body>
</html>
    """


@app.post("/generate-ideas", response_model=GenerateIdeasResponse)
def generate_ideas(payload: GenerateIdeasRequest) -> GenerateIdeasResponse:
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY is not set.")

    user_prompt = (
        f"Business name: {payload.business_name}\n"
        f"Business type: {payload.business_type}\n\n"
        "Generate three social media post ideas for this business."
    )

    try:
        response = client.responses.create(
            model="gpt-4o-mini",
            instructions=SYSTEM_PROMPT,
            input=user_prompt,
            temperature=0.7,
            max_output_tokens=200,
        )

        raw_text = response.output_text.strip()
        parsed = json.loads(raw_text)
        ideas = parsed.get("ideas")

        if not isinstance(ideas, list) or len(ideas) != 3 or not all(isinstance(i, str) and i.strip() for i in ideas):
            raise ValueError("Model output did not contain exactly three string ideas.")

        cleaned_ideas = [idea.strip() for idea in ideas]
        return GenerateIdeasResponse(ideas=cleaned_ideas)

    except json.JSONDecodeError as exc:
        raise HTTPException(status_code=502, detail=f"Model returned non-JSON output: {exc}") from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Failed to generate ideas: {exc}") from exc
