
import time
import threading

from extensions import db
from models.sensor import Sensor
from models.reading import Reading
from models.alert import Alert
from sensor_simulator import SensorSimulator
from services.reading_service import ReadingService
from config import Config


class SimulationService:


    def __init__(self, app):
        self._app = app
        self._simulator = SensorSimulator()
        self._thread = None

    def start(self):

        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def _run(self):

        time.sleep(2)  
        while True:
            self._generate_cycle()
            time.sleep(Config.SIMULATION_INTERVAL_SECONDS)

    def _generate_cycle(self):

        with self._app.app_context():
            sensors = Sensor.query.filter_by(is_active=True).all()
            for index, sensor in enumerate(sensors):
                self._process_sensor(sensor, index)
            db.session.commit()

            ReadingService.cleanup_old_readings()
            db.session.commit()

    def _process_sensor(self, sensor, config_index):

        temp, humidity = self._simulator.generate_reading(sensor.id, config_index)

        reading = Reading(
            sensor_id=sensor.id,
            temperature=temp,
            humidity=humidity,
        )
        db.session.add(reading)

        alert_infos = self._simulator.check_alerts(sensor, temp, humidity)
        for info in alert_infos:
            alert = Alert(sensor_id=sensor.id, **info)
            db.session.add(alert)
