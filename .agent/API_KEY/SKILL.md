# 📡 AI Story Book Creator – API Documentation

## 🚀 Overview

This API powers the AI Story Book Creator application using:

* Image Source → Unsplash
* Story Generation → Google Gemini (Model: **gemini-2.5-flash**)

---

## 🔐 Authentication

All external APIs require keys:

### Unsplash

* Access Key → `UNSPLASH_ACCESS_KEY`
* Secret Key → `UNSPLASH_SECRET_KEY`

### Gemini

* API Key → `GEMINI_API_KEY`

⚠️ Store keys in `.env` (Never expose in frontend)

---

## 🌐 Base URL

```id="api_base"
http://localhost:5000/api
```

---

## 📌 Endpoint: Generate Story Book

### 🔹 POST `/generate`

Generate a storybook based on user input.

---

### 📥 Request Body

```json id="req_body"
{
  "keyword": "magic forest"
}
```

---

### ⚙️ Backend Flow

1. Receive keyword
2. Fetch images from Unsplash
3. Generate story using Gemini (2.5 Flash)
4. Split into scenes
5. Map images to scenes
6. Return structured response

---

## 🖼️ Unsplash API Integration

### 🔹 Endpoint

```id="unsplash_endpoint"
GET https://api.unsplash.com/search/photos
```

### 🔹 Parameters

| Param     | Value      |
| --------- | ---------- |
| query     | keyword    |
| client_id | ACCESS_KEY |

---

### 🔹 Example

```bash id="unsplash_example"
https://api.unsplash.com/search/photos?query=forest&client_id=YOUR_KEY
```

---

### 🔹 Response (Simplified)

```json id="unsplash_res"
{
  "results": [
    {
      "urls": {
        "regular": "image_url"
      }
    }
  ]
}
```

---

## 🧠 Gemini API Integration (2.5 Flash)

### 🔹 Endpoint

```id="gemini_endpoint"
POST https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=GEMINI_API_KEY
```

---

### 🔹 Request Body

```json id="gemini_req"
{
  "contents": [
    {
      "parts": [
        {
          "text": "Create a 5-scene story about magic forest. Return as numbered scenes."
        }
      ]
    }
  ]
}
```

---

### 🔹 Response (Simplified)

```json id="gemini_res"
{
  "candidates": [
    {
      "content": {
        "parts": [
          {
            "text": "1. Scene one...\n2. Scene two..."
          }
        ]
      }
    }
  ]
}
```

---

## 🔄 Final API Response

```json id="final_res"
{
  "keyword": "magic forest",
  "pages": [
    {
      "scene": "Scene 1 text...",
      "image": "image_url_1"
    },
    {
      "scene": "Scene 2 text...",
      "image": "image_url_2"
    }
  ]
}
```

---

## 🧩 Scene Processing Logic

### Step 1: Split Story

```python id="split_logic"
scenes = story.split("\n")
```

---

### Step 2: Map Images

```python id="map_logic"
image = images[i % len(images)]
```

---

## ⚠️ Error Handling

### 🔴 No Images Found

```json id="err1"
{
  "error": "No images found"
}
```

### 🔴 Gemini Failure

```json id="err2"
{
  "error": "Story generation failed"
}
```

---

## 🚀 Performance Tips

* Cache images for repeated keywords
* Limit Unsplash results (5–10 images)
* Use async requests

---

## 🔐 Security Best Practices

* Store keys in `.env`
* Do NOT expose keys in frontend
* Rotate leaked keys immediately

---

## 🧪 Example Curl Request

```bash id="curl_ex"
curl -X POST http://localhost:5000/api/generate \
-H "Content-Type: application/json" \
-d '{"keyword":"space adventure"}'
```

---

## 📈 Future API Extensions

### 🔹 GET `/story/:id`

* Retrieve saved story

### 🔹 POST `/save`

* Save story to database

### 🔹 POST `/tts`

* Convert story to voice

---

## 🏁 Conclusion

This API enables:

* AI-driven storytelling
* Dynamic image mapping
* Scalable storybook generation

👉 Built for extensibility & production readiness 🚀
