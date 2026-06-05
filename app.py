from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    card = None

    if request.method == "POST":
        card = {
            "date": request.form.get("date"),
            "team1": request.form.get("team1"),
            "team2": request.form.get("team2"),
            "prediction": request.form.get("prediction"),
            "ou": request.form.get("ou"),
            "xg1": float(request.form.get("xg1")),
            "xg2": float(request.form.get("xg2"))
        }

    return render_template("index.html", card=card)

if __name__ == "__main__":
    app.run(debug=True)