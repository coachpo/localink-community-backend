from flask import Flask, app, jsonify

def create_app():
    app = Flask(__name__)

    # Additional setup, if needed
    return app

if __name__ == '__main__':
    app = create_app()

    @app.route('/', methods=['GET'])
    def hello_world():
        return jsonify(message='Welcome to Localink!')

    app.run(debug=True)