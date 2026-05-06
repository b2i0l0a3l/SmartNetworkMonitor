
import random
import math
from datetime import datetime


# Default sensor configurations with realistic base values
SENSOR_CONFIGS = [
    {
        'name': 'غرفة المعيشة',  # Living Room
        'location': 'الطابق الأول - غرفة المعيشة',
        'base_temp': 23.0,
        'base_humidity': 45.0,
        'temp_variance': 2.0,
        'humidity_variance': 5.0,
    },
    {
        'name': 'المطبخ',  # Kitchen
        'location': 'الطابق الأول - المطبخ',
        'base_temp': 25.0,
        'base_humidity': 55.0,
        'temp_variance': 4.0,
        'humidity_variance': 10.0,
    },
    {
        'name': 'غرفة الخادم',  # Server Room
        'location': 'الطابق السفلي - غرفة الخادم',
        'base_temp': 20.0,
        'base_humidity': 35.0,
        'temp_variance': 3.0,
        'humidity_variance': 5.0,
    },
    {
        'name': 'غرفة النوم',  # Bedroom
        'location': 'الطابق الثاني - غرفة النوم',
        'base_temp': 21.0,
        'base_humidity': 40.0,
        'temp_variance': 1.5,
        'humidity_variance': 4.0,
    },
    {
        'name': 'الخارج',  # Outdoor
        'location': 'السطح الخارجي',
        'base_temp': 18.0,
        'base_humidity': 60.0,
        'temp_variance': 6.0,
        'humidity_variance': 15.0,
    },
]


class SensorSimulator:


    def __init__(self):
        self._state = {}  # Track previous values for smooth transitions

    def generate_reading(self, sensor_id, config_index=0):

        config = SENSOR_CONFIGS[config_index % len(SENSOR_CONFIGS)]
        now = datetime.utcnow()

        # Daily cycle factor (warmer during day, cooler at night)
        hour = now.hour + now.minute / 60.0
        daily_factor = math.sin((hour - 6) * math.pi / 12)  # Peak at noon

        # Get or initialize state for smooth transitions
        if sensor_id not in self._state:
            self._state[sensor_id] = {
                'temp_offset': 0.0,
                'humidity_offset': 0.0,
            }

        state = self._state[sensor_id]

        # Random walk (smooth transitions)
        state['temp_offset'] += random.gauss(0, 0.3)
        state['humidity_offset'] += random.gauss(0, 0.5)

        # Clamp offsets to prevent runaway values
        state['temp_offset'] = max(-config['temp_variance'],
                                   min(config['temp_variance'], state['temp_offset']))
        state['humidity_offset'] = max(-config['humidity_variance'],
                                       min(config['humidity_variance'], state['humidity_offset']))

        # Occasional spike (5% chance)
        spike_temp = 0
        spike_humidity = 0
        if random.random() < 0.05:
            spike_temp = random.choice([-1, 1]) * random.uniform(3, 8)
        if random.random() < 0.03:
            spike_humidity = random.choice([-1, 1]) * random.uniform(5, 15)

        # Calculate final values
        temperature = (
            config['base_temp']
            + daily_factor * config['temp_variance'] * 0.5
            + state['temp_offset']
            + spike_temp
        )

        humidity = (
            config['base_humidity']
            - daily_factor * config['humidity_variance'] * 0.3  # Inverse: drier during hot
            + state['humidity_offset']
            + spike_humidity
        )

        # Clamp to realistic ranges
        temperature = round(max(-10, min(55, temperature)), 1)
        humidity = round(max(5, min(99, humidity)), 1)

        return temperature, humidity

    def check_alerts(self, sensor, temperature, humidity):

        alerts = []

        if temperature > sensor.max_temp_threshold:
            diff = temperature - sensor.max_temp_threshold
            severity = 'critical' if diff > 5 else 'warning'
            alerts.append({
                'alert_type': 'high_temp',
                'severity': severity,
                'message': f'⚠️ درجة حرارة مرتفعة في {sensor.name}: {temperature}°C (الحد: {sensor.max_temp_threshold}°C)',
                'value': temperature,
                'threshold': sensor.max_temp_threshold,
            })

        if temperature < sensor.min_temp_threshold:
            diff = sensor.min_temp_threshold - temperature
            severity = 'critical' if diff > 5 else 'warning'
            alerts.append({
                'alert_type': 'low_temp',
                'severity': severity,
                'message': f'❄️ درجة حرارة منخفضة في {sensor.name}: {temperature}°C (الحد: {sensor.min_temp_threshold}°C)',
                'value': temperature,
                'threshold': sensor.min_temp_threshold,
            })

        if humidity > sensor.max_humidity_threshold:
            diff = humidity - sensor.max_humidity_threshold
            severity = 'critical' if diff > 10 else 'warning'
            alerts.append({
                'alert_type': 'high_humidity',
                'severity': severity,
                'message': f'💧 رطوبة مرتفعة في {sensor.name}: {humidity}% (الحد: {sensor.max_humidity_threshold}%)',
                'value': humidity,
                'threshold': sensor.max_humidity_threshold,
            })

        if humidity < sensor.min_humidity_threshold:
            diff = sensor.min_humidity_threshold - humidity
            severity = 'critical' if diff > 10 else 'warning'
            alerts.append({
                'alert_type': 'low_humidity',
                'severity': severity,
                'message': f'🏜️ رطوبة منخفضة في {sensor.name}: {humidity}% (الحد: {sensor.min_humidity_threshold}%)',
                'value': humidity,
                'threshold': sensor.min_humidity_threshold,
            })

        return alerts
