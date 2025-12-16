import time
from weather import get_weather_data
from battery_monitor import get_battery_status
from energy_manager import optimize_energy

def main():
    print("🔋 IoT Battery Adapter Started...")
    print("✅ Program is running...\n")

    while True:
        print("⏳ Fetching data...")

        weather = get_weather_data()
        if weather is None:
            print("⚠️ Weather data not available, using defaults.")
            weather = {
                "temperature": 0,
                "cloudiness": 0,
                "humidity": 0,
                "weather": "unknown"
            }

        battery = get_battery_status()
        if battery is None:
            print("⚠️ Battery info not available, using simulated data.")
            battery = {"percentage": 50, "plugged_in": True}

        actions = optimize_energy(weather, battery)

        print("\n🌦 Weather Status:", weather)
        print("🔋 Battery Status:", battery)
        print("⚙️ Energy Optimization Actions:")
        for action in actions:
            print(" -", action)

        print("-" * 40)
        time.sleep(2)   # ⬅️ VERY IMPORTANT (2 seconds for testing)

if __name__ == "__main__":
    main()
