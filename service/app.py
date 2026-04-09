from flask import Flask, request, jsonify
from model_training.load_and_predict import predict as predictCode
from base64 import b64decode
from werkzeug.exceptions import HTTPException

def create_app():
    app = Flask(__name__)

    @app.errorhandler(HTTPException)
    def handle_exception(e):
        """Return JSON instead of HTML for HTTP errors."""
        data = {
            "status": e.code,
            "title": e.name
        }
        return jsonify(data), e.code

    @app.route("/", methods=["POST"])
    @app.route("/predict", methods=["POST"])
    def predict():
        encoded_script = request.form["encoded_script"]
        script = b64decode(encoded_script.encode('ascii')).decode("ascii")
        prediction = predictCode(script)
        return jsonify(prediction), 200
    
    return app