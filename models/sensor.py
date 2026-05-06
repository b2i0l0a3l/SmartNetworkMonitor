
from datetime import datetime
from extensions import db


class Sensor(db.Model):
    __tablename__ = 'sensors'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    sensor_type = db.Column(db.String(50), default='DHT22')
    is_active = db.Column(db.Boolean, default=True)
    min_temp_threshold = db.Column(db.Float, default=10.0)
    max_temp_threshold = db.Column(db.Float, default=35.0)
    min_humidity_threshold = db.Column(db.Float, default=20.0)
    max_humidity_threshold = db.Column(db.Float, default=80.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    readings = db.relationship(
        'Reading', backref='sensor', lazy='dynamic',
        order_by='Reading.timestamp.desc()'
    )
    alerts = db.relationship(
        'Alert', backref='sensor', lazy='dynamic',
        order_by='Alert.timestamp.desc()'
    )

    def to_dict(self):
        latest = self.readings.first()
        return {
            'id': self.id,
            'name': self.name,
            'location': self.location,
            'sensor_type': self.sensor_type,
            'is_active': self.is_active,
            'min_temp_threshold': self.min_temp_threshold,
            'max_temp_threshold': self.max_temp_threshold,
            'min_humidity_threshold': self.min_humidity_threshold,
            'max_humidity_threshold': self.max_humidity_threshold,
            'latest_temperature': latest.temperature if latest else None,
            'latest_humidity': latest.humidity if latest else None,
            'latest_reading_time': latest.timestamp.isoformat() if latest else None,
        }
