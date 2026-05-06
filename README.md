# DeepPuzzleSolver
A full-stack web application that uses Deep Learning to solve puzzles from uploaded images. This project features a Flask backend and a clean HTML/JS frontend.

🚀 Live Demo
You can view the live project here: https://deeppuzzlesolver.onrender.com

🛠️ Project Structure
The project is organized into two main parts:

backend/: Contains the Flask API (app.py), the puzzle-solving logic (model/), and auxiliary utilities.

frontend/: Contains the user interface (index.html, style.css, script.js).

⚙️ Local Setup
1. Clone the repository
Bash
git clone https://github.com/7390Harshil/DeepPuzzleSolver.git
cd backend
2. Set up the Backend
It is recommended to use a virtual environment:

Bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
cd backend
python app.py
3. Open the Frontend
Simply open frontend/index.html in your browser, or access it via the Flask local URL (usually [http://127.0.0.1:5000](http://127.0.0.1:5000)).

☁️ Deployment on Render
Backend (Web Service)
Build Command: pip install -r requirements.txt

Start Command: gunicorn backend.app:app

Root Directory: (Keep blank if requirements.txt is in the main folder)

Environment Variables
If your model requires specific versions or keys, add them in the Render Environment tab:

PYTHON_VERSION: 3.10.0 (Recommended for stability)

🧪 How it Works
Upload: User uploads an image of a puzzle via the frontend.

Process: The Flask backend receives the image and passes it to the solve_puzzle function.

Model: The deep learning model analyzes the image and generates a solved output.

Result: The processed image is sent back and displayed to the user without browser caching issues.

🧰 Tech Stack
Backend: Python, Flask, Gunicorn, Flask-CORS

Deep Learning: Flask, Flask-CORS, Gunicorn , Numpy , Pandas , opencv-python

Frontend: HTML5, CSS3, JavaScript
