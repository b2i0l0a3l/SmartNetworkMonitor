
from extensions import db
from models.sensor import Sensor
from sensor_simulator import SENSOR_CONFIGS


def seed_sensors():

    if Sensor.query.count() == 0:
        for config in SENSOR_CONFIGS:
            sensor = Sensor(
                name=config['name'],
                location=config['location'],
                sensor_type='DHT22',
                is_active=True, 
            )
            db.session.add(sensor)
        db.session.commit()
        print(f"Seeded {len(SENSOR_CONFIGS)} sensors.")
