import pyttsx3
import threading

# ---------------- VOICE SETTINGS ----------------
VOICE_RATE = 170      # 150 = slower, 190 = faster
VOICE_VOLUME = 1.0    # 0.0 to 1.0

# ---------------- ALERT MESSAGES ----------------
ALERT_MESSAGES = {
    "Men at Work": "Caution. Men at work ahead.",
    "Pedestrian Crossing": "Pedestrian crossing ahead. Slow down.",
    "Speed Breaker": "Speed breaker ahead. Reduce speed.",
    "No Entry": "No entry. Please stop.",
    "Stop": "Stop immediately.",
    "Go Slow": "Go slow. Drive carefully.",
    "U-Turn prohibited": "U-turn is prohibited.",
    "Accident prone zone": "Accident prone zone ahead. Drive carefully.",
    "Sharp turn": "Sharp turn ahead. Slow down.",
    "Narrow road": "Narrow road ahead. Proceed carefully.",
    "School zone": "School zone ahead. Reduce speed.",
    "Barricades": "Barricades ahead. Proceed carefully.",
    "Traffic cones": "Traffic cones ahead. Drive carefully.",
    "Three way Junction": "Three way junction ahead. Be alert.",
    "Speed Limit 10": "Speed limit 10.",
    "Speed Limit 20": "Speed limit 20.",
    "Speed Limit 30": "Speed limit 30.",
    "Speed Limit 40": "Speed limit 40.",
    "Speed Limit 50": "Speed limit 50.",
    "Speed Limit 60": "Speed limit 60."
}

# ---------------- GLOBAL STATE ----------------
is_speaking = False

# ---------------- INTERNAL SPEAK FUNCTION ----------------
def _speak(message):
    global is_speaking
    is_speaking = True

    engine = pyttsx3.init()
    engine.setProperty("rate", VOICE_RATE)
    engine.setProperty("volume", VOICE_VOLUME)

    engine.say(message)
    engine.runAndWait()
    engine.stop()

    is_speaking = False

# ---------------- PUBLIC FUNCTION ----------------
def speak_alert(label):
    message = ALERT_MESSAGES.get(
        label,
        f"Warning. {label} ahead."
    )

    thread = threading.Thread(target=_speak, args=(message,))
    thread.daemon = True
    thread.start()