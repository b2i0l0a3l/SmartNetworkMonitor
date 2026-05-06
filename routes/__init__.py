
from routes.views import views_bp
from routes.api_sensors import sensors_bp
from routes.api_readings import readings_bp
from routes.api_alerts import alerts_bp
from routes.api_stats import stats_bp


def register_blueprints(app):
    """Register all route blueprints with the Flask app."""
    app.register_blueprint(views_bp)
    app.register_blueprint(sensors_bp)
    app.register_blueprint(readings_bp)
    app.register_blueprint(alerts_bp)
    app.register_blueprint(stats_bp)
