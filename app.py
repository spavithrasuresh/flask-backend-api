from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "Backend is running successfully"}

@app.route("/health")
def health():
    return {"status": "API is healthy 🚀"}

@app.route("/users")
def users():
    return {
        "users": [
            {"id": 1, "name": "Pavithra", "role": "Backend Developer"},
            {"id": 2, "name": "Demo User", "role": "Tester"}
        ]
    }

if __name__ == "__main__":
    app.run(debug=True)
