from flask import Flask, jsonify, render_template, request
from pymongo import MongoClient
import json

app = Flask(__name__)

# ---------------- PART 1: API ROUTE ----------------
@app.route("/api")
def api_data():
    with open("data.json", "r") as file:
        data = json.load(file)
    return jsonify(data)


# ---------------- PART 2: MongoDB Form ----------------
client = MongoClient("YOUR_MONGODB_ATLAS_CONNECTION_STRING")
db = client["flask_db"]
collection = db["users"]

@app.route("/", methods=["GET", "POST"])
def form():
    error = None
    if request.method == "POST":
        try:
            name = request.form["name"]
            email = request.form["email"]

            collection.insert_one({
                "name": name,
                "email": email
            })

            return render_template("success.html")

        except Exception as e:
            error = str(e)

    return render_template("form.html", error=error)


if __name__ == "__main__":
    app.run(debug=True)
