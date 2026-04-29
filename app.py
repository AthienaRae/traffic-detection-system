from flask import Flask, render_template, request
import os
from detect import process_video

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_VIDEO = "static/output.mp4"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["video"]

        input_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(input_path)

        process_video(input_path, OUTPUT_VIDEO)

        return render_template("index.html", video=True)

    return render_template("index.html", video=False)

if __name__ == "__main__":
    app.run(debug=True)