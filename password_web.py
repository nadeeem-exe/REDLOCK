import math
from typing import Tuple

from flask import Flask, Response, jsonify, render_template_string, request
from werkzeug.exceptions import BadRequest

from password_core import CHARACTER_ALPHABET, MAX_LENGTH, MIN_LENGTH, generate_password


app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Secure Password Generator</title>
  <style>
    :root { color-scheme: light dark; font-family: system-ui, sans-serif; }
    body { margin: 0; min-height: 100vh; display: grid; place-items: center; background: #101827; color: #eef2ff; }
    main { box-sizing: border-box; width: min(92vw, 460px); padding: 2rem; border: 1px solid #334155; border-radius: 16px; background: #1e293b; }
    h1 { margin-top: 0; font-size: 1.6rem; }
    label { display: block; margin: 1rem 0 .4rem; }
    input, button { box-sizing: border-box; width: 100%; padding: .8rem; border-radius: 8px; font: inherit; }
    input { border: 1px solid #64748b; background: #0f172a; color: inherit; }
    button { margin-top: .8rem; border: 0; background: #4f46e5; color: white; cursor: pointer; font-weight: 650; }
    button.secondary { background: #334155; }
    #status { min-height: 1.5em; color: #cbd5e1; }
    .hint { color: #cbd5e1; font-size: .9rem; }
  </style>
</head>
<body>
  <main>
    <h1>Secure Password Generator</h1>
    <p class="hint">Generated locally using Python's cryptographically secure randomness.</p>
    <label for="length">Password length ({{ min_length }}–{{ max_length }})</label>
    <input id="length" type="number" min="{{ min_length }}" max="{{ max_length }}" value="20">
    <button id="generate" type="button">Generate password</button>
    <label for="password">Password</label>
    <input id="password" type="text" readonly autocomplete="off" spellcheck="false">
    <p id="status" role="status" aria-live="polite"></p>
    <button id="copy" class="secondary" type="button">Copy to clipboard</button>
  </main>
  <script>
    const lengthInput = document.querySelector("#length");
    const passwordInput = document.querySelector("#password");
    const status = document.querySelector("#status");

    document.querySelector("#generate").addEventListener("click", async () => {
      status.textContent = "";
      try {
        const response = await fetch("/api/generate", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ length: Number(lengthInput.value) })
        });
        const result = await response.json();
        if (!response.ok) throw new Error(result.error || "Could not generate password.");
        passwordInput.value = result.password;
        status.textContent = `Estimated strength: ${result.rating} (${result.entropy_bits} bits)`;
      } catch (error) {
        status.textContent = error.message;
      }
    });

    document.querySelector("#copy").addEventListener("click", async () => {
      if (!passwordInput.value) {
        status.textContent = "Generate a password first.";
        return;
      }
      try {
        await navigator.clipboard.writeText(passwordInput.value);
        status.textContent = "Password copied to clipboard.";
      } catch (error) {
        status.textContent = "Clipboard access failed. Copy the password manually.";
      }
    });
  </script>
</body>
</html>
"""


@app.get("/")
def index() -> str:
    return render_template_string(PAGE, min_length=MIN_LENGTH, max_length=MAX_LENGTH)


@app.post("/api/generate")
def generate() -> Tuple[Response, int]:
    if not request.is_json:
        return jsonify(error="Content-Type must be application/json."), 415

    try:
        data = request.get_json()
    except BadRequest:
        return jsonify(error="Request body must be valid JSON."), 400

    if not isinstance(data, dict):
        return jsonify(error="Request body must be a JSON object."), 400

    length = data.get("length")
    if isinstance(length, bool) or not isinstance(length, int):
        return jsonify(error="Length must be an integer."), 400
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        return jsonify(error=f"Length must be between {MIN_LENGTH} and {MAX_LENGTH}."), 400

    estimated_bits = math.floor(length * math.log2(len(CHARACTER_ALPHABET)))
    if estimated_bits < 60:
        rating = "Fair"
    elif estimated_bits < 80:
        rating = "Good"
    else:
        rating = "Strong"

    return jsonify(
        password=generate_password(length),
        rating=rating,
        entropy_bits=estimated_bits,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False)
