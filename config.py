"""
Application configuration.
Centralizes all settings in one place.
"""
import os


class Config:
    """Base configuration."""
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    INSTANCE_DIR = os.path.join(BASE_DIR, 'instance')

    os.makedirs(INSTANCE_DIR, exist_ok=True)

    SECRET_KEY = os.environ.get('SECRET_KEY', 'iot-smart-monitor-secret-key')
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        f'sqlite:///{os.path.join(INSTANCE_DIR, "iot_monitor.db")}'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    SIMULATION_INTERVAL_SECONDS = 5
    READING_RETENTION_HOURS = 2
    MAX_HISTORY_HOURS = 24
    MAX_ALERTS_PER_PAGE = 50
