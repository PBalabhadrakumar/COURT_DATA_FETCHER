from flask import Flask
from app.routes import main
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "app", "templates"),
    static_folder=os.path.join(BASE_DIR, "app", "static")
)

app.register_blueprint(main)

if __name__ == "__main__":
    app.run(debug=True)
