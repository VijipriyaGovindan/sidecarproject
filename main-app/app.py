# main-app/app.py
import os
import urllib.request
from flask import Flask
app = Flask(__name__)
@app.route("/")
def index():
    # 1. Read env var injected via ARM 'appSettingName'
    log_dir = os.environ.get("APP_LOG_DIR", "/var/log/app")
    os.makedirs(log_dir, exist_ok=True)
    # 2. Write to the shared volume mount
    with open(f"{log_dir}/shared.txt", "w") as f:
        f.writelines("Hello written by Main Container!")
        f.writelines("Added content written by Main Container!")
    # 3. Call the Sidecar Container over localhost:8081
    try:
      sidecar_reply = urllib.request.urlopen("http://localhost:8081/read", timeout=3).read().decode()
    except Exception as e:
     sidecar_reply = f"Sidecar unreachable: {e}"
    return f"Main App OK | Sidecar says: [{sidecar_reply}]"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

