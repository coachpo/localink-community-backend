from flask import Flask

from routes import initialize_routes
from flask_cors import CORS

app = Flask(__name__)

# Register routes
initialize_routes(app, url_prefix="/api")

if __name__ == "__main__":
    app.run(debug=True)
    CORS(app)
