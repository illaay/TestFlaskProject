from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello_flask():
    return "Hello, Flask!"


@app.route("/user/<username>")
def hello_user(username):
    return f"Hello, {username}!"


if __name__ == "__main__":
    app.run(debug=True, port=5000)
