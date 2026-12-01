from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    mileage = None
    error = None

    if request.method == "POST":
        # 1. Read the values the user typed in the form
        distance = float(request.form["distance"])
        fuel = float(request.form["fuel"])

        # 2. Check the values and calculate
        if distance <= 0 or fuel <= 0:
            error = "Please enter values greater than 0"
        else:
            mileage = round(distance / fuel, 2)   # Mileage = Distance / Fuel

    # 3. Send the result back to the HTML page
    return render_template("index.html", mileage=mileage, error=error)


if __name__ == "__main__":
    app.run(debug=True)
