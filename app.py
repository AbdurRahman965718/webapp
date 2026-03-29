from flask import Flask
import socket
import os

app = Flask(__name__)

@app.route("/")
def home():
    hostname = socket.gethostname()
    commit = os.getenv("COMMIT_HASH", "unknown")

    return f"""
    <h1>VM Hostname: {hostname}</h1>
    <h2>Commit Hash: {commit}</h2>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
