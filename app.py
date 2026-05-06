"""
IoT Smart Temperature Monitor
==============================
Application entry point. Assembles all components.
"""
from flask import Flask
from flask_cors import CORS

from config import Config
from extensions import db
from routes import register_blueprints
from seed import seed_sensors
from services.simulation_service import SimulationService


def create_app():
    
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app)
    db.init_app(app)

    register_blueprints(app)

    with app.app_context():
        db.create_all()
        seed_sensors()

    return app


if __name__ == '__main__':
    app = create_app()

    simulation = SimulationService(app)
    simulation.start()

    print("Server running at http://localhost:5000")
    app.run(debug=False, host='0.0.0.0', port=5000)
