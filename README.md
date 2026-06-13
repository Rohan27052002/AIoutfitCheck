# AI Outfit Checker

A mobile-first web app that analyzes shirt + pants color combinations and gives you a style verdict — powered by KMeans color extraction and a rule-based styling engine.

---

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the server

```bash
python main.py
```

Or with uvicorn directly:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 3. Open in browser

- **Desktop:** http://localhost:8000
- **Mobile (same WiFi):** http://YOUR_LOCAL_IP:8000
  - Find your IP: `ipconfig` (Windows) or `ifconfig` / `ip addr` (Mac/Linux)

---

## Project Structure

```
ai-outfit-checker/
├── main.py              # FastAPI app + /analyze/ endpoint
├── color_extractor.py   # KMeans dominant color extraction
├── color_utils.py       # RGB → color name mapping
├── styling_rules.py     # Outfit verdict rule engine
├── requirements.txt
└── static/
    └── index.html       # Mobile-first frontend
```

## API

### `POST /analyze/`

**Form fields:**
- `shirt` — image file (JPEG/PNG/WebP)
- `pant` — image file (JPEG/PNG/WebP)

**Response:**
```json
{
  "shirt_color": "white",
  "shirt_hex": "#f2f0ec",
  "pant_color": "navy",
  "pant_hex": "#1a2456",
  "verdict": "great",
  "score": 92,
  "message": "Crisp and polished. Works for any occasion."
}
```

**Verdict levels:** `great` · `good` · `average` · `bad`

---

## How It Works

1. **Color Extraction** — OpenCV reads the image, resizes it to 100×100, removes near-white background pixels, then runs KMeans (k=3) to find the dominant cluster.
2. **Color Naming** — The dominant RGB is mapped to a plain English color name (white, black, navy, blue, beige, grey, red, green, etc.)
3. **Styling Rules** — A curated rule table and heuristic fallback return a verdict + styling tip.

---

## Mobile Usage

On iOS/Android, the file input uses `capture="environment"` to open the rear camera directly. The layout stacks vertically and all buttons are touch-friendly (48px+ tap targets).
