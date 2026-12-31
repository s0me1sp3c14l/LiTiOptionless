from bubble_plugins import BubblePlugin
import subprocess

class Plugin(BubblePlugin):
    wheel_spec = {"up": "timer_plus", "down": "timer_minus", "delay": 75, "ratchet": True}
    gauge_kind = "timer"
    has_thumbwheel = True

    def config_schema(self):
        return [
            {"key": "timer_mode", "type": "select", "label": "⏱️ Zeit-Modus", "options": [
                {"value": "countdown", "label": "⏳ Countdown-Timer (mit Donut-Skala)"},
                {"value": "stopwatch", "label": "⏱️ Stoppuhr (aufwärts + Runden)"},
                {"value": "alarm", "label": "⏰ Wecker / Alarm-Countdown"}
            ], "default": "countdown"},
            {"key": "default_minutes", "type": "int", "label": "Standard-Dauer (Minuten)", "default": 5, "min": 1, "max": 180},
            {"key": "show_scale_ticks", "type": "bool", "label": "Donut-Skala mit Zeit-Markierungen (Ticks)", "default": True},
            {"key": "alarm_sound", "type": "bool", "label": "Akustisches Signal bei Ablauf", "default": True},
            {"key": "glow_color", "type": "color", "state": "idle", "label": "Bereit-Skala", "default": "#F59E0B"},
            {"key": "running_color", "type": "color", "state": "running", "label": "Laufend-Skala", "default": "#10B981"},
            {"key": "alarm_color", "type": "color", "state": "alarm", "label": "Alarm-Farbe", "default": "#EF4444"},
        ]

    def context_menu(self, slot_item):
        return [
            {"id": "timer_toggle", "label": "⏯️ Start / Pause"},
            {"id": "timer_reset", "label": "🔄 Zurücksetzen"},
            {"id": "preset_5", "label": "☕ 5 Min. Tee / Fokus"},
            {"id": "preset_25", "label": "🍅 25 Min. Pomodoro"},
        ]

    def on_menu_action(self, menu_id, slot_item, context=None):
        if menu_id in ("preset_5", "preset_25"):
            mins = 5 if menu_id == "preset_5" else 25
            subprocess.Popen(["notify-send", "-t", "2000", "LiTiO Timer", f"{mins} Minuten gesetzt"])
            return True
        return False
