from config import LOW_LIGHT_THRESHOLD, LOW_BATTERY_THRESHOLD

def optimize_energy(weather, battery):
    actions = []

    # Low sunlight condition
    if weather["cloudiness"] > LOW_LIGHT_THRESHOLD:
        actions.append("Reducing sensor sampling rate")
        actions.append("Switching to low-power mode")

    # Low battery condition
    if battery["percentage"] < LOW_BATTERY_THRESHOLD:
        actions.append("Disabling non-critical sensors")
        actions.append("Increasing sleep intervals")

    # Normal condition
    if not actions:
        actions.append("Running in normal power mode")

    return actions
