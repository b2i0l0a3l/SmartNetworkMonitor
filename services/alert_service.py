
from extensions import db
from models.alert import Alert
from config import Config


class AlertService:

    @staticmethod
    def get_alerts(acknowledged=None):

        query = Alert.query
        if acknowledged == 'false':
            query = query.filter_by(is_acknowledged=False)
        elif acknowledged == 'true':
            query = query.filter_by(is_acknowledged=True)
        return query.order_by(Alert.timestamp.desc()).limit(Config.MAX_ALERTS_PER_PAGE).all()

    @staticmethod
    def acknowledge(alert_id):
        alert = Alert.query.get_or_404(alert_id)
        alert.is_acknowledged = True
        db.session.commit()
        return alert

    @staticmethod
    def acknowledge_all():
        Alert.query.filter_by(is_acknowledged=False).update({'is_acknowledged': True})
        db.session.commit()

    @staticmethod
    def get_active_count():
        return Alert.query.filter_by(is_acknowledged=False).count()
