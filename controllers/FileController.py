from flask import Blueprint, render_template, request, send_file, redirect, url_for
import io
from models.FileModel import FileModel

file_routes = Blueprint("file_routes", __name__)

@file_routes.route('/')
def home():
    files = FileModel.get_all_files()
    return render_template("index.html", files=files)

@file_routes.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    if not file:
        return "No file selected!"

    FileModel.upload_file(file.filename, file.content_type, file.read())
    return redirect(url_for('file_routes.home'))

@file_routes.route('/download/<int:file_id>')
def download(file_id):
    file = FileModel.get_file(file_id)

    if not file:
        return "File not found!"

    name, ftype, data = file

    return send_file(
        io.BytesIO(data),
        mimetype=ftype,
        as_attachment=True,
        download_name=name
    )

@file_routes.route('/delete/<int:file_id>')
def delete(file_id):
    FileModel.delete_file(file_id)
    return redirect(url_for('file_routes.home'))

@file_routes.route('/delete-multiple', methods=['POST'])
def delete_multiple():
    ids = request.json.get("ids", [])
    FileModel.delete_multiple(ids)
    return {"status": "success"}