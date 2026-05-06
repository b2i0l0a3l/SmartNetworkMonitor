"""Sensor API routes."""
from flask import Blueprint, jsonify
from services.sensor_service import SensorService

sensors_bp = Blueprint('sensors', __name__, url_prefix='/api/sensors')


@sensors_bp.route('/')
def get_all():
    sensors = SensorService.get_all()
    return jsonify([s.to_dict() for s in sensors])


@sensors_bp.route('/<int:sensor_id>/toggle', methods=['POST'])
def toggle(sensor_id):
    sensor = SensorService.toggle(sensor_id)
    return jsonify(sensor.to_dict())
