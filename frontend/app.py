from flask import Flask, render_template, request, redirect
import requests

app = Flask(__name__)

BACKEND_URL = "http://backend:5000/login"

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        requests.post(BACKEND_URL, json={"email": email})
        return redirect(f"/home?email={email}")
    return render_template("login.html")

@app.route("/home")
def home():
    email = request.args.get("email")
    return render_template("home.html", email=email)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)