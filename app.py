from flask import Flask, render_template, request, jsonify, redirect, url_for
import pickle
import numpy as np

app = Flask(__name__)
# LOGIN PAGE
@app.route("/")
def login():
    return render_template("login.html")


# CHECK LOGIN
@app.route("/login", methods=["POST"])
def check_login():

    username = request.form["username"]
    password = request.form["password"]

    if username == "admin" and password == "1234":
        return redirect(url_for("home"))
    else:
       return render_template("login.html", error="Invalid Username or Password")

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)


@app.route("/home")
def home():
    return render_template("index.html")


@app.route("/main")
def main():
    return render_template("predict.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        cgpa = float(data["cgpa"])
        internship = int(data["internship"])
        projects = int(data["projects"])
        backlogs = int(data["backlogs"])
        communication = int(data["communication"])

        features = np.array([[cgpa, internship, projects, backlogs, communication]])

        # Get probability
        prob = model.predict_proba(features)[0][1]
        percent = round(prob * 100, 2)

        # Decision logic
        if percent >= 70:
            result = f"🎉 High chance of placement ({percent}%)"
            quote = "Excellent profile! Keep improving your technical and communication skills to secure top placements."

        elif percent >= 40:
            result = f"🙂 Moderate chance of placement ({percent}%)"
            quote = "You are on the right track. Try doing more internships and projects to increase your placement chances."

        else:
            result = f"⚠️ Low chance of placement ({percent}%)"
            quote = "Focus on improving your skills. Work on more projects, gain internship experience, and improve communication."

        return jsonify({
            "result": result,
            "quote": quote
        })

    except Exception as e:
        return jsonify({
            "result": "Error in prediction",
            "error": str(e)
        })


if __name__ == "__main__":
    app.run(debug=True)