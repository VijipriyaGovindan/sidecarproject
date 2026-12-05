# sidecar-app/sidecar.py
import os
from flask import Flask
app = Flask(__name__)
@app.route("/read")
def read_shared_file():
    # Read from the sidecar's mount path mapped to the same volumeSubPath
    watch_dir = os.environ.get("SIDECAR_WATCH_DIR", "/watched-logs")
    file_path = f"{watch_dir}/shared.txt"
    if os.path.exists(file_path):
       with open(file_path, "r") as f:
         return f"Read from shared volume: '{f.read()}'"
    return "Shared file not found yet."
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)