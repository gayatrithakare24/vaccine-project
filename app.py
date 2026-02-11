from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Store children data
children = []

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/add_child", methods=["POST"])
def add_child():
    name = request.form["name"]
    city = request.form["city"]
    center = request.form["center"]

    vaccinations = random.randint(1, 5)

    child = {
        "name": name,
        "city": city,
        "center": center,
        "vaccinations": vaccinations
    }

    children.append(child)

    return jsonify({"message": "Child added successfully!"})

@app.route("/get_children")
def get_children():
    return jsonify(children)

if __name__ == "__main__":
    app.run(debug=True)
