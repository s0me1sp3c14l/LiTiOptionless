from bubble_plugins import BubblePlugin
import subprocess

class Plugin(BubblePlugin):
    wheel_spec = {"up": "mic_vol_up", "down": "mic_vol_down", "delay": 60, "ratchet": False}
    gauge_kind = "mic"
    def context_menu(self, slot_item):
        return [{"id": "toggle_mic", "label": "🎙️ Mikrofon Stumm umschalten"}]
    def on_menu_action(self, menu_id, slot_item, context=None):
        if menu_id == "toggle_mic":
            subprocess.Popen(["pactl", "set-source-mute", "@DEFAULT_SOURCE@", "toggle"]); return True
        return False
