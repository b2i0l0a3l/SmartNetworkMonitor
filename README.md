# IoT Smart Temperature Monitor

Ein vollständiges IoT-Temperaturüberwachungssystem mit Echtzeit-Web-Dashboard, simulierten Sensoren und intelligentem Alarmsystem.

---

## Projektübersicht

Dieses Projekt simuliert ein IoT-Sensornetzwerk zur Überwachung von **Temperatur** und **Luftfeuchtigkeit** in verschiedenen Räumen. Die Messwerte werden in Echtzeit auf einem modernen Web-Dashboard dargestellt.

### Hauptfunktionen

- **5 virtuelle Sensoren** — Wohnzimmer, Küche, Serverraum, Schlafzimmer, Außenbereich
- **Echtzeit-Dashboard** — automatische Aktualisierung alle 5 Sekunden
- **Interaktive Diagramme** — Temperaturverlauf mit 1h/6h/24h Filtern (Chart.js)
- **Alarmsystem** — automatische Benachrichtigungen bei Grenzwertüberschreitungen
- **REST-API** — 8 Endpunkte für Sensoren, Messwerte, Alarme und Statistiken
- **Dunkles Glasmorphismus-Design** — modernes UI mit Animationen

---

## Architektur

Das Projekt folgt einer **sauberen Schichtarchitektur** mit klarer Trennung der Verantwortlichkeiten:

```
SmartNetworkMonitor/
├── app.py                          # Einstiegspunkt (Application Factory)
├── config.py                       # Zentrale Konfiguration
├── extensions.py                   # Flask-Erweiterungen
├── seed.py                         # Datenbank-Seeder
├── sensor_simulator.py             # Sensordaten-Simulation
│
├── models/                         # Datenschicht
│   ├── __init__.py
│   ├── sensor.py                   # Sensor-Modell
│   ├── reading.py                  # Messwert-Modell
│   └── alert.py                    # Alarm-Modell
│
├── services/                       # Geschäftslogik
│   ├── __init__.py
│   ├── sensor_service.py           # Sensor-Verwaltung
│   ├── reading_service.py          # Messwert-Abfragen
│   ├── alert_service.py            # Alarm-Verwaltung
│   └── simulation_service.py       # Hintergrund-Simulation
│
├── routes/                         # API-Schicht (Flask Blueprints)
│   ├── __init__.py                 # Blueprint-Registrierung
│   ├── views.py                    # HTML-Seiten
│   ├── api_sensors.py              # /api/sensors/*
│   ├── api_readings.py             # /api/readings/*
│   ├── api_alerts.py               # /api/alerts/*
│   └── api_stats.py                # /api/stats
│
├── templates/
│   └── index.html                  # Dashboard-Seite
├── static/
│   ├── css/style.css               # Styling
│   └── js/dashboard.js             # Frontend-Logik
│
└── requirements.txt                # Python-Abhängigkeiten
```

### Architekturprinzipien

| Prinzip | Umsetzung |
|---------|-----------|
| **Single Responsibility** | Jede Datei hat genau eine Aufgabe |
| **Separation of Concerns** | Routes → Services → Models |
| **Application Factory** | `create_app()` in `app.py` |
| **Blueprint-Architektur** | Jede API-Gruppe als eigener Blueprint |
| **Zentrale Konfiguration** | Alle Einstellungen in `config.py` |

---

## Installation & Start

### Voraussetzungen

- Python 3.10+
- pip

### Schritte

```bash
# 1. Repository klonen
git clone 
cd SmartNetworkMonitor

# 2. Virtuelle Umgebung erstellen und aktivieren
python3 -m venv venv
source venv/bin/activate

# 3. Abhängigkeiten installieren
pip install -r requirements.txt

# 4. Anwendung starten
python app.py
```

### Im Browser öffnen

```
http://localhost:5000
```

---

## API-Dokumentation

### Sensoren

| Methode | Endpunkt | Beschreibung |
|---------|----------|--------------|
| `GET` | `/api/sensors/` | Alle Sensoren abrufen |
| `POST` | `/api/sensors/<id>/toggle` | Sensor ein-/ausschalten |

### Messwerte

| Methode | Endpunkt | Beschreibung |
|---------|----------|--------------|
| `GET` | `/api/readings/latest` | Aktuelle Messwerte pro Sensor |
| `GET` | `/api/readings/history?hours=1&sensor_id=1` | Historische Daten |

### Alarme

| Methode | Endpunkt | Beschreibung |
|---------|----------|--------------|
| `GET` | `/api/alerts/?acknowledged=false` | Aktive Alarme abrufen |
| `POST` | `/api/alerts/<id>/acknowledge` | Alarm bestätigen |
| `POST` | `/api/alerts/acknowledge-all` | Alle Alarme bestätigen |

### Statistiken

| Methode | Endpunkt | Beschreibung |
|---------|----------|--------------|
| `GET` | `/api/stats` | Dashboard-Zusammenfassung |

---

## Technologie-Stack

| Komponente | Technologie |
|------------|-------------|
| **Backend** | Python, Flask |
| **Datenbank** | SQLite + SQLAlchemy ORM |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Diagramme** | Chart.js |
| **Design** | Glasmorphismus, Dark Mode |
| **Schriftart** | Inter (Google Fonts) |

---

## Konfiguration

Alle Einstellungen befinden sich in `config.py`:

| Einstellung | Standardwert | Beschreibung |
|-------------|-------------|--------------|
| `SIMULATION_INTERVAL_SECONDS` | `5` | Intervall der Sensorsimulation |
| `READING_RETENTION_HOURS` | `2` | Aufbewahrungsdauer der Messwerte |
| `MAX_HISTORY_HOURS` | `24` | Maximale Historienlänge |
| `MAX_ALERTS_PER_PAGE` | `50` | Maximale Alarme pro Abfrage |

Umgebungsvariablen werden ebenfalls unterstützt:

```bash
export SECRET_KEY="mein-geheimer-schluessel"
export DATABASE_URL="sqlite:///pfad/zur/datenbank.db"
```

---

## Lizenz

Dieses Projekt ist frei zur Nutzung und Weiterentwicklung.
