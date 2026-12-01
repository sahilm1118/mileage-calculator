from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    values = {}

    if request.method == "POST":
        # 1. Read the values the user typed in the form
        values = request.form          # kept so the boxes stay filled
        start = float(request.form["start"])
        end = float(request.form["end"])
        fuel = float(request.form["fuel"])
        price = float(request.form["price"])

        # 2. Check the values
        if start < 0 or end <= start:
            error = "End reading must be greater than start reading"
        elif fuel <= 0 or price <= 0:
            error = "Fuel and price must be greater than 0"
        else:
            # 3. Calculate
            distance = end - start              # km travelled
            mileage = distance / fuel           # km per litre
            total_cost = fuel * price           # money spent on fuel
            cost_per_km = total_cost / distance # money spent per km

            result = {
                "distance": round(distance, 2),
                "mileage": round(mileage, 2),
                "total_cost": round(total_cost, 2),
                "cost_per_km": round(cost_per_km, 2),
            }

    # 4. Send everything back to the HTML page
    return render_template("index.html", result=result, error=error, values=values)


if __name__ == "__main__":
    app.run(debug=True)
