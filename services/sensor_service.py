
from extensions import db
from models.sensor import Sensor


class SensorService:

    @staticmethod
    def get_all():
        return Sensor.query.all()

    @staticmethod
    def get_by_id(sensor_id):
        return Sensor.query.get_or_404(sensor_id)

    @staticmethod
    def get_active():
        return Sensor.query.filter_by(is_active=True).all()

    @staticmethod
    def toggle(sensor_id):
        sensor = Sensor.query.get_or_404(sensor_id)
        sensor.is_active = not sensor.is_active
        db.session.commit()
        return sensor

    @staticmethod
    def get_stats():

        sensors = Sensor.query.filter_by(is_active=True).all()
        temps, humids = [], []
        for s in sensors:
            reading = s.readings.first()
            if reading:
                temps.append(reading.temperature)
                humids.append(reading.humidity)

        return {
            'total_sensors': Sensor.query.count(),
            'active_sensors': len(sensors),
            'avg_temperature': round(sum(temps) / len(temps), 1) if temps else 0,
            'avg_humidity': round(sum(humids) / len(humids), 1) if humids else 0,
        }
