from bubble_plugins import BubblePlugin
import subprocess

class Plugin(BubblePlugin):
    wheel_spec = {"up": "power_profile_up", "down": "power_profile_down", "delay": 240, "ratchet": True, "debounce": 0.30}
    gauge_kind = "pwr"

    def config_schema(self):
        return [
            {"key": "show_scale_ticks", "type": "bool", "label": "📐 120°-Stufenmarkierungen im Donut-Gauge", "default": True},
            {"key": "pwr_low_color", "type": "color", "state": "power-saver", "label": "Gauge (Energiesparen • 120°)", "default": "#22C55E"},
            {"key": "state_power-saver_fill", "type": "color", "state": "power-saver", "label": "Bubble-Füllung", "default": "#14291E"},
            {"key": "state_power-saver_icon_color", "type": "color", "state": "power-saver", "label": "Icon-Farbe", "default": "#4ADE80"},
            {"key": "pwr_mid_color", "type": "color", "state": "balanced", "label": "Gauge (Ausgewogen • 240°)", "default": "#EAB308"},
            {"key": "state_balanced_fill", "type": "color", "state": "balanced", "label": "Bubble-Füllung", "default": "#2A2412"},
            {"key": "state_balanced_icon_color", "type": "color", "state": "balanced", "label": "Icon-Farbe", "default": "#FACC15"},
            {"key": "pwr_high_color", "type": "color", "state": "performance", "label": "Gauge (Leistung • 360°)", "default": "#EF4444"},
            {"key": "state_performance_fill", "type": "color", "state": "performance", "label": "Bubble-Füllung", "default": "#2D1418"},
            {"key": "state_performance_icon_color", "type": "color", "state": "performance", "label": "Icon-Farbe", "default": "#F87171"}
        ]

    def get_state(self, slot_item):
        pstate = (slot_item or {}).get("_preview_state", "")
        if pstate in ("power-saver", "balanced", "performance"):
            return self.manifest.get("states", {}).get(pstate, {})
        try:
            cur = subprocess.check_output(["powerprofilesctl", "get"], text=True, timeout=0.25, stderr=subprocess.DEVNULL).strip()
            if cur in ("power-saver", "balanced", "performance"):
                return self.manifest.get("states", {}).get(cur, {})
        except Exception:
            pass
        return self.manifest.get("states", {}).get("power-saver", {})

    def context_menu(self, slot_item):
        return [
            {"id": "power-saver", "label": "🟢 Energiesparen"},
            {"id": "balanced", "label": "🟡 Ausbalanciert"},
            {"id": "performance", "label": "🔴 Höchstleistung"},
        ]

    def on_menu_action(self, menu_id, slot_item, context=None):
        if menu_id in ("power-saver", "balanced", "performance"):
            subprocess.Popen(["powerprofilesctl", "set", menu_id])
            return True
        return False
