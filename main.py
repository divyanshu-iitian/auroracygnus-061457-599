# main.py

import logging
from flask import Flask
from api.routes import initialize_routes

def create_app():
    """Create and configure an instance of the Flask application."""
    app = Flask(__name__)

    # Configure logging
    logging.basicConfig(level=logging.DEBUG)

    # Initialize routes
    initialize_routes(app)

    return app

if __name__ == "__main__":
    try:
        app = create_app()
        app.run(debug=True, host='0.0.0.0', port=5000)
    except Exception as e:
        logging.error(f"An error occurred: {e}")