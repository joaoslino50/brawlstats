Brawlstats – Flask Recommender

Run locally
- python3 -m venv .venv
- source .venv/bin/activate (Windows: .venv\\Scripts\\activate)
- pip install -r requirements.txt
- python app.py

Run with Docker
- docker build -t joaoslino/brawlstats:latest .
- docker run --rm -p 8000:8000 joaoslino/brawlstats:latest

