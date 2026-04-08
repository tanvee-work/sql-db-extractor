from flask import Blueprint, render_template, request
from models.ExtractModel import ExtractModel

extract_routes = Blueprint("extract_routes", __name__)

@extract_routes.route("/extract", methods=["GET", "POST"])
def extract():
    if request.method == "POST":
        file = request.files.get("file")
        if not file:
            return "No file uploaded"

        result = ExtractModel.process_file(file)
        return render_template("extract.html", result=result)

    return render_template("extract.html")
