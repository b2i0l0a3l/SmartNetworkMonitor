"""Reading API routes."""
from flask import Blueprint, jsonify, request
from services.sensor_service import SensorService
from services.reading_service import ReadingService

readings_bp = Blueprint('readings', __name__, url_prefix='/api/readings')


@readings_bp.route('/latest')
def latest():
    sensors = SensorService.get_active()
    result = ReadingService.get_latest_for_active_sensors(sensors)
    return jsonify(result)


@readings_bp.route('/history')
def history():
    sensor_id = request.args.get('sensor_id', type=int)
    hours = request.args.get('hours', 1, type=int)
    readings = ReadingService.get_history(sensor_id=sensor_id, hours=hours)
    return jsonify([r.to_dict() for r in readings])
