import psutil

def get_battery_status():
    battery = psutil.sensors_battery()
    if battery is None:
        return None

    return {
        "percentage": battery.percent,
        "plugged_in": battery.power_plugged
    }
