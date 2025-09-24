from flask import Flask, render_template, request
import logging
from recommender import recommend
from topmaker import top3
import json

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logging.getLogger('werkzeug').setLevel(logging.WARNING)

with open("data/brawlers.json") as f:
    brawlers = json.load(f)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        selected_playstyle = request.form.get("playstyle")
        if not selected_playstyle:
            fav_playstyles = request.form.getlist("fav_playstyle")
            selected_playstyle = fav_playstyles[0] if fav_playstyles else None

        answers = {
            "playstyle": selected_playstyle,
            "difficulty": request.form.get("difficulty"),
            "fav_mode": request.form.getlist("fav_mode"),
            "fav_brawler": request.form.getlist("fav_brawler")
        }

        scores = recommend(answers, brawlers)
        user_top3 = top3(scores)
        return render_template("result.html", user_top3=user_top3)


    all_playstyles = sorted({data["playstyle"] for data in brawlers.values()})
    all_modes = list(brawlers[list(brawlers.keys())[0]]["best_modes"])
    all_brawlers = list(brawlers.keys())
    return render_template("index.html", all_brawlers=all_brawlers, all_modes=all_modes, all_playstyles=all_playstyles)

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)