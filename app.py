from flask import Flask, request, render_template
from utils.mrz_validator import validate_mrz
from utils.hasher import hash_file
import os

# Set upload folder
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Create Flask app
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Home page
@app.route('/')
def index():
    return render_template('index.html')

# Upload and process image
@app.route('/upload', methods=['POST'])
def upload_passport():
    file = request.files['file']
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(file_path)

    # Extract and validate MRZ
    mrz_data, valid = validate_mrz(file_path)

    # Only hash if MRZ is valid
    file_hash = hash_file(file_path) if valid else None

    return render_template('index.html', mrz=mrz_data, valid=valid, file_hash=file_hash)

# Run app
if __name__ == "__main__":
    app.run(debug=True)
