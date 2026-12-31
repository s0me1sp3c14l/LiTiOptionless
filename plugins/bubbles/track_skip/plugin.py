from bubble_plugins import BubblePlugin

class Plugin(BubblePlugin):
    wheel_spec = {"up": "XF86AudioNext", "down": "XF86AudioPrev", "delay": 120, "ratchet": True, "debounce": 0.14}
    has_thumbwheel = True

    def default_config(self):
        cfg = super().default_config()
        cfg["wheel_mode"] = "ratchet"
        cfg["trigger_thumbwheel"] = "none"
        return cfg

    def config_schema(self):
        return [
            {"key": "skip_ring_color", "type": "color", "label": "⭕ Skip-Ring-Farbe (Outline)", "default": "#06B6D4"},
            {"key": "skip_dot_color", "type": "color", "label": "🟢 LED-Punkt-Farbe (Indikator)", "default": "#22C55E"},
            {"key": "balance_color", "type": "color", "label": "⚖️ Balance- / Spul-Bogen-Farbe", "default": "#38BDF8"},
        ]
