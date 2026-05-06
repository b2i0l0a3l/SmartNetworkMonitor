
from datetime import datetime, timedelta

from models.reading import Reading
from config import Config


class ReadingService:

    @staticmethod
    def get_latest_for_active_sensors(sensors):

        result = []
        for sensor in sensors:
            reading = sensor.readings.first()
            if reading:
                data = reading.to_dict()
                data['sensor_name'] = sensor.name
                data['sensor_location'] = sensor.location
                result.append(data)
        return result

    @staticmethod
    def get_history(sensor_id=None, hours=1):

        hours = min(hours, Config.MAX_HISTORY_HOURS)
        since = datetime.utcnow() - timedelta(hours=hours)

        query = Reading.query.filter(Reading.timestamp >= since)
        if sensor_id:
            query = query.filter_by(sensor_id=sensor_id)

        return query.order_by(Reading.timestamp.asc()).all()

    @staticmethod
    def get_total_count():
        return Reading.query.count()

    @staticmethod
    def cleanup_old_readings():

        cutoff = datetime.utcnow() - timedelta(hours=Config.READING_RETENTION_HOURS)
        Reading.query.filter(Reading.timestamp < cutoff).delete()
