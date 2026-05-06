"""Stats API routes."""
from flask import Blueprint, jsonify
from services.sensor_service import SensorService
from services.reading_service import ReadingService
from services.alert_service import AlertService

stats_bp = Blueprint('stats', __name__, url_prefix='/api')


@stats_bp.route('/stats')
def get_stats():
    sensor_stats = SensorService.get_stats()
    sensor_stats['total_readings'] = ReadingService.get_total_count()
    sensor_stats['active_alerts'] = AlertService.get_active_count()
    return jsonify(sensor_stats)
