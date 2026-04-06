# 📖 AI Story Book Creator (Flask Version) – Development Plan

## 🚀 Project Overview

A Flask-based web app that:

* Takes user input (keyword/story idea)
* Fetches images from Unsplash
* Generates story using Google Gemini
* Displays a multi-page storybook UI

---

## 🎯 Why Flask?

✅ Easy backend setup
✅ API keys safe (no exposure)
✅ Fast MVP build
✅ Python AI ecosystem support

---

## 🧠 Core Workflow

1. User enters keyword (e.g., "space adventure")
2. Flask backend receives request
3. Backend:

   * Calls Unsplash → get images
   * Calls Gemini → generate story
4. Process story → split scenes
5. Return JSON to frontend
6. Frontend renders book pages

---

## 🏗️ Architecture

### Backend (Flask)

* Routes:

  * `/generate` → main API
* Services:

  * image_service.py
  * ai_service.py

### Frontend

* HTML + CSS + JS (your current UI)
* Fetch from Flask API

---

## 📁 Folder Structure

```id="c5jzt8"
/project
  app.py
  /templates
    index.html
  /static
    style.css
    app.js
  /services
    image_service.py
    ai_service.py
  .env
```

---

## ⚙️ Backend Implementation

### 🔹 Step 1: Install

```bash
pip install flask requests python-dotenv
```

---

### 🔹 Step 2: Environment (.env)

```env
UNSPLASH_KEY=your_key
GEMINI_KEY=your_key
```

---

### 🔹 Step 3: Flask App (app.py)

```python id="s9c1yo"
from flask import Flask, render_template, request, jsonify
import requests
import os

app = Flask(__name__)

UNSPLASH_KEY = os.getenv("UNSPLASH_KEY")
GEMINI_KEY = os.getenv("GEMINI_KEY")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    keyword = data.get("keyword")

    # 1. Fetch Image
    img_res = requests.get(
        f"https://api.unsplash.com/search/photos",
        params={"query": keyword, "client_id": UNSPLASH_KEY}
    ).json()

    image_url = img_res["results"][0]["urls"]["regular"]

    # 2. Generate Story
    prompt = f"Create a 5-scene story about {keyword}"

    gemini_res = requests.post(
        f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_KEY}",
        json={
            "contents": [{"parts": [{"text": prompt}]}]
        }
    ).json()

    story = gemini_res["candidates"][0]["content"]["parts"][0]["text"]

    return jsonify({
        "image": image_url,
        "story": story
    })

if __name__ == "__main__":
    app.run(debug=True)
```

---

## 🌐 Frontend (index.html update)

```js id="b8z7r2"
async function createStory() {
  const keyword = document.getElementById("keyword").value;

  const res = await fetch("/generate", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ keyword })
  });

  const data = await res.json();

  document.getElementById("book").innerHTML = `
    <img src="${data.image}" />
    <div class="page">${data.story}</div>
  `;
}
```

---

## 🔥 Phase 2 Improvements

### 1. Scene Splitting

Convert story into:

```json
[
  "Scene 1...",
  "Scene 2..."
]
```

---

### 2. Multiple Images

* Fetch 5 images
* Map each scene

---

### 3. Smart Matching

* Extract keywords
* Match best image

---

## 🧪 Testing

* Invalid keyword
* No image found
* API error handling

---

## ⚠️ Security

✅ API keys सुरक्षित
❌ Never expose in frontend

---

## 🚀 Deployment

* Backend → Render / Railway
* Frontend → same Flask server

---

## 💰 Future Scaling

* Add database (MongoDB)
* User accounts
* Saved stories
* Subscription plans

---

## 🏁 Final Vision

👉 AI-powered storybook generator
👉 Personalized kids stories
👉 Tamil-first platform

---

## 💡 Conclusion

Flask version =
✔ Secure
✔ Scalable
✔ Production-ready path

👉 Strong base for startup 🚀
