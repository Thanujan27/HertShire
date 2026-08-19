from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

app = Flask(__name__)

app.config.from_object(Config)

db = SQLAlchemy(app)


@app.route("/")
def home():

    return "<h1>Welcome to IntelliHire</h1>"


if __name__ == "__main__":

    app.run(debug=True)