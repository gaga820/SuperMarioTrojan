from flask import Flask, request, render_template, send_from_directory
import os, base64
from datetime import datetime

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Route to serve uploaded screenshots
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

# Route to display all screenshots
@app.route('/')
def index():
    screenshots = sorted(os.listdir(UPLOAD_FOLDER))
    screenshot_urls = [f"/uploads/{f}" for f in screenshots]
    return render_template('index.html', screenshots=screenshot_urls)

# Route to receive screenshots via POST
@app.route('/upload_screenshot', methods=['POST'])
def upload_screenshot():
    data = request.json
    if not data or 'screenshot' not in data:
        return {"status": "error", "message": "No screenshot provided"}, 400

    image_data = base64.b64decode(data['screenshot'])
    filename = datetime.now().strftime("screenshot_%Y%m%d_%H%M%S.png")
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    with open(filepath, "wb") as f:
        f.write(image_data)

    return {"status": "success", "message": f"Saved as {filename}"}, 200

if __name__ == '__main__':
    app.run()
