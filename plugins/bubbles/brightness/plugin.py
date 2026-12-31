from bubble_plugins import BubblePlugin
class Plugin(BubblePlugin):
    wheel_spec = {"up": "bri_up", "down": "bri_down", "delay": 60, "ratchet": False}
    gauge_kind = "bri"
