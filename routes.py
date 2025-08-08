from flask import Blueprint, render_template, request
from .scraper import fetch_case_details

main = Blueprint("main", __name__)

@main.route("/", methods=["GET", "POST"])
def index():
    result = {}
    if request.method == "POST":
        case_type = request.form["case_type"]
        case_number = request.form["case_number"]
        case_year = request.form["case_year"]
        court_complex_code = request.form["court_complex"]

        result = fetch_case_details(case_type, case_number, case_year, court_complex_code)

    return render_template("index.html", result=result)
