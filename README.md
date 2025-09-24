 # Brawlstats – Brawl Stars Recommender (Flask)

 A simple Flask web app that recommends the top 3 Brawl Stars brawlers based on your preferences (playstyle, difficulty, favorite modes, and favorites). Results are shown in a podium layout with a modern dark UI.

 ## Features
 - Select favorite brawlers, playstyles, and modes
 - Lightweight recommendation logic in `recommender.py`
 - Podium-style results page with gold/silver/bronze accents
 - Clean, responsive dark theme (custom CSS)
 - Docker support (Gunicorn) and multi-arch image instructions

 ## Quick Start

 ### Option A: Run locally (Python)
 1) Create a virtual environment and install dependencies
 ```bash
 python3 -m venv .venv
 source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
 pip install -r requirements.txt
 ```

 2) Start the app
 ```bash
 python app.py
 ```

 3) Open the app
 - http://localhost:8000 (or the port shown in your terminal)

 ### Option B: Run with Docker (production-style)
 1) Build the image
 ```bash
 docker build -t joaoslino/brawlstats:latest .
 ```

 2) Run the container
 ```bash
 docker run --rm -p 8000:8000 joaoslino/brawlstats:latest
 ```

 3) Open the app
 - http://localhost:8000

 ### Optional: Publish a multi-arch image (Apple Silicon + Intel)
 Build and push a manifest that supports both `linux/amd64` and `linux/arm64`:
 ```bash
 docker buildx build --platform linux/amd64,linux/arm64 -t joaoslino/brawlstats:latest --push .
 ```
 Then on any machine:
 ```bash
 docker run --rm -p 8000:8000 joaoslino/brawlstats:latest
 ```

 ## Project Structure
 ```
 app.py                 # Flask app + routes
 recommender.py         # Scoring logic
 questions.py           # (optional) extra question definitions
 static/css/style.css   # Styles for index page
 static/css/result.css  # Styles for podium results
 templates/index.html   # Form (brawlers, modes, playstyles)
 templates/result.html  # Podium results
 data/brawlers.json     # Source data for brawlers
 Dockerfile             # Container build (Gunicorn)
 requirements.txt       # Python dependencies
 ```

 ## How it works (brief)
 - The form posts user selections to `/`.
 - `recommend(answers, brawlers)` computes a simple score per brawler:
   - Match on playstyle and difficulty
   - Points for overlapping favorite modes
   - Bonus if the brawler is in favorites
 - `topmaker.py` derives the top 3, rendered in `result.html`.

 ## Development Tips
 - If you want live reload, run locally with `flask --app app run --debug` (or `python app.py` with `debug=True`).
 - For Docker dev hot-reload, mount the project as a volume and use the Flask dev server instead of Gunicorn.
 - If you don’t see `print` output, consider using `app.logger.info(...)` and ensure the dev server/reloader isn’t swallowing logs.

 ## Requirements
 See `requirements.txt` (Flask + Gunicorn).

 ## License
 MIT © João

