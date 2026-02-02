from flask import Flask, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

@app.route("/login", methods=["POST"])
def login():
    email = request.json.get("email")
    cursor = db.cursor()

    cursor.execute("INSERT IGNORE INTO users (email) VALUES (%s)", (email,))
    db.commit()

    return jsonify({"message": "Login successful", "email": email})

@app.route("/health")
def health():
    return "Backend is running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
