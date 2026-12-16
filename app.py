from flask import Flask,render_template,request
from calculations import analyze_data
app = Flask(__name__)
MAX_DATA_POINTS = 10000
MAX_INPUT_LENGTH =100000
@app.route("/",methods=["GET","POST"])
def index():
    if request.method == "POST":
        raw_data = request.form.get("data","")
        try:
            if not raw_data:
                raise ValueError ("please input your dataset")
            if len(raw_data) > MAX_INPUT_LENGTH:
                raise ValueError("Input is too large")
            normalized_data = raw_data.replace(","," ")
            values = normalized_data.split()
            if len(values) > MAX_DATA_POINTS:
                raise ValueError("Maximum 10000 values are allowed.")
            data = [float(value) for value in values]
            results = analyze_data(data)
            return render_template("index.html",results=results,raw_data=raw_data)
        except ValueError as e:
            return render_template("index.html",error=str(e),raw_data=raw_data)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)