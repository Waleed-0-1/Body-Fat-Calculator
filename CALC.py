
from flask import Flask, render_template, request , redirect, url_for

app = Flask(__name__)

@app.route("/bf", methods=["GET", "POST"])
def bodyfat():
    if request.method == "POST":
        weight = int(request.form["weight"])
        height = float(request.form["height"]) / 100   
        age = int(request.form["age"])
        gender = int(request.form["gender"]) 

        bmi = weight / (height ** 2)
        bodyfat = (1.20 * bmi) + (0.23 * age) - (10.8 * gender) - 5.4

        return redirect(url_for("bodyfat", result=round(bodyfat, 2)))

    # 👉 If redirected (GET with ?result=..)
    result = request.args.get("result")
    return render_template("index.html", bodyfat=result)

if __name__ == "__main__":
    app.run(debug=True)

