from bubble_plugins import BubblePlugin
import subprocess

class Plugin(BubblePlugin):
    wheel_spec = {"up": "fine_vol_up", "down": "fine_vol_down", "delay": 60, "ratchet": False}
    gauge_kind = "vol"
    def config_schema(self):
        return [
            {"key": "allow_overdrive", "type": "bool", "label": "Overdrive bis 150 % erlauben", "default": True},
            {"key": "overdrive_ratchet", "type": "bool", "label": "Mausrad-Rastpunkt bei 100 %", "default": True},
            {"key": "glow_color", "type": "color", "state": "normal", "label": "Gauge (0–100 %)", "default": "#A855F7"},
            {"key": "fill_color", "type": "color", "state": "normal", "label": "Bubble", "default": "#221C30"},
            {"key": "icon_color", "type": "color", "state": "normal", "label": "Icon-Farbe", "default": "#FFFFFF"},
            {"key": "overdrive_color", "type": "color", "state": "overdrive", "label": "Overdrive (> 100 %)", "default": "#FF1EAD"},
            {"key": "overdrive_fill_color", "type": "color", "state": "overdrive", "label": "Bubble (Overdrive)", "default": "#38142C"},
            {"key": "overdrive_sparkle", "type": "bool", "state": "overdrive", "label": "Sparkle aktivieren", "default": True},
            {"key": "overdrive_sparkle_color", "type": "color", "state": "overdrive", "label": "Sparkle-Farbe", "default": "#FFFFFF"},
            {"key": "state_overdrive_icon_color", "type": "color", "state": "overdrive", "label": "Icon-Farbe", "default": "#FF1EAD"},
            {"key": "mute_gauge_color", "type": "color", "state": "muted", "label": "Gauge (Stumm)", "default": "#64748B"},
            {"key": "mute_dim_gauge", "type": "bool", "state": "muted", "label": "Gauge bei Stumm dimmen", "default": True},
            {"key": "state_muted_icon_color", "type": "color", "state": "muted", "label": "Icon-Farbe", "default": "#94A3B8"},
        ]

    def context_menu(self, slot_item):
        return [
            {"id": "toggle_mute", "label": "🔇 Stummschalten (Mute)"},
            {"id": "open_mixer", "label": "🎚️ Audio-Mixer öffnen"},
        ]

    def on_menu_action(self, menu_id, slot_item, context=None):
        if menu_id == "toggle_mute":
            subprocess.Popen(["wpctl", "set-mute", "@DEFAULT_AUDIO_SINK@", "toggle"])
            return True
        if menu_id == "open_mixer":
            subprocess.Popen(["pavucontrol"])
            return True
        return False
