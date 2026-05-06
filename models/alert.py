
from datetime import datetime
from extensions import db


class Alert(db.Model):
    __tablename__ = 'alerts'

    id = db.Column(db.Integer, primary_key=True)
    sensor_id = db.Column(db.Integer, db.ForeignKey('sensors.id'), nullable=False)
    alert_type = db.Column(db.String(50), nullable=False)
    severity = db.Column(db.String(20), nullable=False)
    message = db.Column(db.String(500), nullable=False)
    value = db.Column(db.Float, nullable=False)
    threshold = db.Column(db.Float, nullable=False)
    is_acknowledged = db.Column(db.Boolean, default=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    def to_dict(self):
        return {
            'id': self.id,
            'sensor_id': self.sensor_id,
            'sensor_name': self.sensor.name if self.sensor else 'Unknown',
            'alert_type': self.alert_type,
            'severity': self.severity,
            'message': self.message,
            'value': round(self.value, 1),
            'threshold': self.threshold,
            'is_acknowledged': self.is_acknowledged,
            'timestamp': self.timestamp.isoformat(),
        }
