import random
import datetime

def get_mock_sensor_data():
    phases = ["STARTUP", "STEADY-STATE", "SHUTDOWN"]
    phase = random.choices(phases, weights=[0.2, 0.6, 0.2])[0]
    now = datetime.datetime.utcnow().isoformat() + "Z"
    # Simulate sensor readings
    if phase == "STARTUP":
        rpm = random.randint(500, 2000)
        pressure = random.uniform(10, 30)
    elif phase == "STEADY-STATE":
        rpm = random.randint(1900, 2100)
        pressure = random.uniform(28, 32)
    else:  # SHUTDOWN
        rpm = random.randint(0, 800)
        pressure = random.uniform(5, 15)
    # Randomly inject anomaly
    if random.random() < 0.1:
        status = "anomaly"
        alert_message = "Abnormal sensor reading detected!"
        rpm += random.randint(200, 500)
    else:
        status = "normal"
        alert_message = None
    return {
        "timestamp": now,
        "current_phase": phase,
        "sensor_readings": {"rpm": rpm, "pressure": pressure},
        "status": status,
        "alert_message": alert_message
    }
