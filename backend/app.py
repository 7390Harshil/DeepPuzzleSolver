from flask import Flask, request, send_file, make_response, send_from_directory
from flask_cors import CORS
import os
# Ensure your model folder and predict.py exist
from model.predict import solve_puzzle

app = Flask(__name__)
CORS(app)

# Define paths relative to this file (backend/app.py)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Moves up one level from 'backend' then into 'frontend'
FRONTEND_DIR = os.path.abspath(os.path.join(BASE_DIR, "..", "frontend"))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    # Serves the main HTML file
    return send_file(os.path.join(FRONTEND_DIR, "index.html"))

@app.route("/<path:filename>")
def serve_static(filename):
    # This catches 'style.css' and 'script.js' and finds them in the frontend folder
    return send_from_directory(FRONTEND_DIR, filename)

@app.route("/upload", methods=["POST"])
def upload_file():
    try:
        if 'file' not in request.files:
            return "No file uploaded", 400
            
        file = request.files["file"]
        path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(path)

        # Processing the puzzle
        output_path = solve_puzzle(path)

        # Send file with cache-control
        response = make_response(send_file(output_path, mimetype='image/png'))
        response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
        return response

    except Exception as e:
        print("ERROR:", str(e))
        return f"Error occurred: {str(e)}", 500

if __name__ == "__main__":
    # Render uses the PORT environment variable
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)