from flask import Flask, request, send_file, make_response
from flask_cors import CORS
import os
# Ensure your model folder and predict.py exist
from model.predict import solve_puzzle

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return "Backend Running"

@app.route("/upload", methods=["POST"])
def upload_file():
    try:
        if 'file' not in request.files:
            return "No file uploaded", 400
            
        file = request.files["file"]
        path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(path)

        print(f"File received: {path}")

        # Processing the puzzle
        output_path = solve_puzzle(path)

        print(f"Output generated: {output_path}")

        # Send file with cache-control to prevent browser issues
        response = make_response(send_file(output_path, mimetype='image/png'))
        response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
        return response

    except Exception as e:
        print("ERROR:", str(e))
        return f"Error occurred: {str(e)}", 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)