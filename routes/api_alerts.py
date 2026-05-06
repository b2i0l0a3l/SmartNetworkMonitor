"""Alert API routes."""
from flask import Blueprint, jsonify, request
from services.alert_service import AlertService

alerts_bp = Blueprint('alerts', __name__, url_prefix='/api/alerts')


@alerts_bp.route('/')
def get_all():
    acknowledged = request.args.get('acknowledged')
    alerts = AlertService.get_alerts(acknowledged=acknowledged)
    return jsonify([a.to_dict() for a in alerts])


@alerts_bp.route('/<int:alert_id>/acknowledge', methods=['POST'])
def acknowledge(alert_id):
    alert = AlertService.acknowledge(alert_id)
    return jsonify(alert.to_dict())


@alerts_bp.route('/acknowledge-all', methods=['POST'])
def acknowledge_all():
    AlertService.acknowledge_all()
    return jsonify({'message': 'done'})
