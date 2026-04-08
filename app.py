from flask import Flask

from controllers.FileController import file_routes
from controllers.ExtractController import extract_routes

app = Flask(__name__)

app.register_blueprint(file_routes)
app.register_blueprint(extract_routes)

if __name__ == "__main__":
    app.run(debug=True)