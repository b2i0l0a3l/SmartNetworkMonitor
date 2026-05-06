/**
 * IoT Smart Temperature Monitor - Dashboard JavaScript
 * Handles real-time data fetching, chart updates, and UI rendering.
 */

const API_BASE = '';
let tempChart = null;
let selectedSensorId = null;
let chartHours = 1;

// ── Initialize ──────────────────────────────────────────────────
document.addEventListener('DOMContentLoaded', () => {
    initChart();
    fetchAll();
    setInterval(fetchAll, 5000);
});

function fetchAll() {
    fetchStats();
    fetchSensors();
    fetchHistory();
    fetchAlerts();
    updateTime();
}

function updateTime() {
    const el = document.getElementById('lastUpdate');
    if (el) el.textContent = new Date().toLocaleTimeString('ar-DZ');
}

// ── Stats ───────────────────────────────────────────────────────
async function fetchStats() {
    try {
        const res = await fetch(`${API_BASE}/api/stats`);
        const d = await res.json();
        setText('statSensors', d.active_sensors);
        setText('statTemp', d.avg_temperature + '°');
        setText('statHumidity', d.avg_humidity + '%');
        setText('statAlerts', d.active_alerts);
        const countEl = document.getElementById('alertCount');
        if (countEl) {
            countEl.textContent = d.active_alerts;
            countEl.style.display = d.active_alerts > 0 ? 'inline' : 'none';
        }
    } catch (e) { console.error('Stats error:', e); }
}

function setText(id, val) {
    const el = document.getElementById(id);
    if (el) el.textContent = val;
}

// ── Sensors ─────────────────────────────────────────────────────
async function fetchSensors() {
    try {
        const res = await fetch(`${API_BASE}/api/sensors`);
        const sensors = await res.json();
        const grid = document.getElementById('sensorsGrid');
        if (!grid) return;
        grid.innerHTML = sensors.map(s => sensorCardHTML(s)).join('');
    } catch (e) { console.error('Sensors error:', e); }
}

function sensorCardHTML(s) {
    const active = s.is_active;
    const temp = s.latest_temperature !== null ? s.latest_temperature.toFixed(1) : '--';
    const hum = s.latest_humidity !== null ? s.latest_humidity.toFixed(1) : '--';
    const tempColor = getTempColor(s.latest_temperature);
    return `
    <div class="sensor-card ${active ? '' : 'inactive'}" onclick="selectSensor(${s.id})">
        <div class="sensor-header">
            <div class="sensor-info">
                <h3>${s.name}</h3>
                <div class="sensor-location">${s.location}</div>
            </div>
            <div class="sensor-status ${active ? '' : 'offline'}"></div>
        </div>
        <div class="sensor-readings">
            <div class="reading-block">
                <div class="reading-value temp" style="background:${tempColor};-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;">${temp}°</div>
                <div class="reading-unit">درجة الحرارة</div>
            </div>
            <div class="reading-block">
                <div class="reading-value humid">${hum}%</div>
                <div class="reading-unit">الرطوبة</div>
            </div>
        </div>
    </div>`;
}

function getTempColor(t) {
    if (t === null) return 'linear-gradient(135deg,#94a3b8,#64748b)';
    if (t > 35) return 'linear-gradient(135deg,#ef4444,#dc2626)';
    if (t > 28) return 'linear-gradient(135deg,#f59e0b,#ef4444)';
    if (t < 10) return 'linear-gradient(135deg,#3b82f6,#06b6d4)';
    return 'linear-gradient(135deg,#f59e0b,#ef4444)';
}

function selectSensor(id) {
    selectedSensorId = (selectedSensorId === id) ? null : id;
    fetchHistory();
    document.querySelectorAll('.sensor-card').forEach((c, i) => {
        c.style.borderColor = '';
    });
}

// ── Chart ───────────────────────────────────────────────────────
function initChart() {
    const ctx = document.getElementById('tempChart');
    if (!ctx) return;
    tempChart = new Chart(ctx, {
        type: 'line',
        data: { labels: [], datasets: [] },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: { mode: 'index', intersect: false },
            plugins: {
                legend: {
                    labels: { color: '#94a3b8', font: { family: 'Inter', size: 11 }, boxWidth: 12, padding: 16 }
                },
                tooltip: {
                    backgroundColor: 'rgba(17,24,39,0.9)',
                    titleColor: '#f0f4f8',
                    bodyColor: '#94a3b8',
                    borderColor: 'rgba(255,255,255,0.1)',
                    borderWidth: 1,
                    cornerRadius: 8,
                    padding: 12,
                }
            },
            scales: {
                x: {
                    grid: { color: 'rgba(255,255,255,0.04)' },
                    ticks: { color: '#64748b', font: { size: 10 }, maxTicksLimit: 10 }
                },
                y: {
                    grid: { color: 'rgba(255,255,255,0.04)' },
                    ticks: { color: '#64748b', font: { size: 10 } }
                }
            },
            elements: {
                point: { radius: 2, hoverRadius: 5 },
                line: { tension: 0.4, borderWidth: 2 }
            }
        }
    });
}

const COLORS = [
    { border: '#3b82f6', bg: 'rgba(59,130,246,0.1)' },
    { border: '#8b5cf6', bg: 'rgba(139,92,246,0.1)' },
    { border: '#06b6d4', bg: 'rgba(6,182,212,0.1)' },
    { border: '#ec4899', bg: 'rgba(236,72,153,0.1)' },
    { border: '#f59e0b', bg: 'rgba(245,158,11,0.1)' },
];

async function fetchHistory() {
    try {
        let url = `${API_BASE}/api/readings/history?hours=${chartHours}`;
        if (selectedSensorId) url += `&sensor_id=${selectedSensorId}`;
        const res = await fetch(url);
        const readings = await res.json();
        updateChart(readings);
    } catch (e) { console.error('History error:', e); }
}

function updateChart(readings) {
    if (!tempChart) return;
    const bySensor = {};
    readings.forEach(r => {
        if (!bySensor[r.sensor_id]) bySensor[r.sensor_id] = [];
        bySensor[r.sensor_id].push(r);
    });

    const datasets = [];
    let labels = [];
    let idx = 0;

    Object.entries(bySensor).forEach(([sid, rds]) => {
        const color = COLORS[idx % COLORS.length];
        const sName = rds[0]?.sensor_name || `Sensor ${sid}`;
        if (rds.length > labels.length) {
            labels = rds.map(r => {
                const d = new Date(r.timestamp);
                return d.toLocaleTimeString('ar-DZ', { hour: '2-digit', minute: '2-digit' });
            });
        }
        datasets.push({
            label: `${sName} °C`,
            data: rds.map(r => r.temperature),
            borderColor: color.border,
            backgroundColor: color.bg,
            fill: true,
        });
        idx++;
    });

    tempChart.data.labels = labels;
    tempChart.data.datasets = datasets;
    tempChart.update('none');
}

function setChartHours(h) {
    chartHours = h;
    document.querySelectorAll('.chart-filter-btn').forEach(b => b.classList.remove('active'));
    event.target.classList.add('active');
    fetchHistory();
}

// ── Alerts ──────────────────────────────────────────────────────
async function fetchAlerts() {
    try {
        const res = await fetch(`${API_BASE}/api/alerts?acknowledged=false`);
        const alerts = await res.json();
        const list = document.getElementById('alertsList');
        if (!list) return;
        if (alerts.length === 0) {
            list.innerHTML = '<div class="no-alerts">لا توجد تنبيهات نشطة</div>';
            return;
        }
        list.innerHTML = alerts.slice(0, 20).map(a => `
            <div class="alert-item ${a.severity}" onclick="ackAlert(${a.id})">
                <div>${a.message}</div>
                <div class="alert-time">${timeAgo(a.timestamp)}</div>
            </div>
        `).join('');
    } catch (e) { console.error('Alerts error:', e); }
}

async function ackAlert(id) {
    try {
        await fetch(`${API_BASE}/api/alerts/${id}/acknowledge`, { method: 'POST' });
        fetchAlerts();
        fetchStats();
    } catch (e) { console.error('Ack error:', e); }
}

async function ackAllAlerts() {
    try {
        await fetch(`${API_BASE}/api/alerts/acknowledge-all`, { method: 'POST' });
        fetchAlerts();
        fetchStats();
    } catch (e) { console.error('AckAll error:', e); }
}

function timeAgo(ts) {
    const diff = Math.floor((Date.now() - new Date(ts).getTime()) / 1000);
    if (diff < 60) return `منذ ${diff} ثانية`;
    if (diff < 3600) return `منذ ${Math.floor(diff/60)} دقيقة`;
    return `منذ ${Math.floor(diff/3600)} ساعة`;
}
