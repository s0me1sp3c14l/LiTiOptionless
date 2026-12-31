from bubble_plugins import BubblePlugin
import subprocess

class Plugin(BubblePlugin):
    wheel_spec = {"up": "media_seek_fwd", "down": "media_seek_back", "delay": 55, "ratchet": False}
    has_thumbwheel = True

    @property
    def modes(self):
        return self.manifest.get("modes", [])

    def config_schema(self):
        return [
            {"key": "active_primary_mode", "type": "select", "label": "🎛️ Aktive Primärfunktion", "options": [
                {"value": "playback", "label": "⏯️ Playback (Play / Pause / Stopp)"},
                {"value": "volume", "label": "🔊 Lautstärke & Mute"},
                {"value": "source", "label": "🎯 Medienquelle / Zielanwendung"}
            ], "default": "playback"},
            {"key": "center_display", "type": "select", "label": "🌊 Bubble-Mitte Darstellung", "options": [
                {"value": "icon", "label": "Zustands-Icon (Play / Pause / Stopp / Stumm)"},
                {"value": "waveform", "label": "Audio-Waveform (reine Wellenform mittig)"},
                {"value": "both", "label": "Zustands-Icon + Audio-Waveform kombiniert"}
            ], "default": "waveform"},
            {"key": "outer_ring_wheel", "type": "select", "label": "⭕ Äußerer Ring (Scrollrad)", "options": [
                {"value": "seek", "label": "⏪⏩ Audio/Video Spulen (Dual-Seek-Arcs)"},
                {"value": "track_skip", "label": "⏮️⏭️ Tracks Vor/Zurück skippen (Outline-Orb)"},
                {"value": "balance", "label": "⚖️ Audio-Balance L/R (Outline-Orb)"},
                {"value": "volume", "label": "🔊 Lautstärke / Overdrive Gauge"},
                {"value": "source", "label": "🎯 Medienquelle / Player durchschalten"}
            ], "default": "seek"},
            {"key": "seek_step", "type": "int", "label": "Spul-Schrittweite (Sekunden)", "default": 5, "min": 1, "max": 60},
            {"key": "target_player", "type": "text", "label": "🎯 Bevorzugte Medienquelle (leer = Auto)", "default": ""},
            {"key": "show_track_title", "type": "bool", "label": "Aktuellen Titel im Orbit-Zentrum anzeigen", "default": True},
            {"key": "seek_color_1", "type": "color", "state": "playing", "label": "Ring / Waveform 1", "default": "#06B6D4"},
            {"key": "seek_color_2", "type": "color", "state": "playing", "label": "Ring / Waveform 2", "default": "#EC4899"},
            {"key": "glow_color", "type": "color", "state": "paused", "label": "Pause Ring", "default": "#A855F7"},
            {"key": "mute_gauge_color", "type": "color", "state": "stopped", "label": "Stopp Ring", "default": "#64748B"},
        ]

    def get_state(self, slot_item):
        it = slot_item or {}
        pmode = it.get("active_primary_mode", "playback")
        mdef = next((m for m in self.modes if m.get("id") == pmode), None)
        st_map = (mdef or {}).get("states") or self.states
        sid = it.get("_preview_state") if it.get("_preview_state") in st_map else next(iter(st_map), "playing")
        sd = st_map.get(sid, {})
        u_icos = it.get("state_icons") or {}
        cdisp = it.get("center_display", "waveform")
        ico = "none" if cdisp == "waveform" else (u_icos.get(sid) or it.get("_custom_icon_override") or sd.get("icon") or "vec:play")
        return {"state": sid, "label": sd.get("label", ""), "icon": ico, "color": sd.get("color", ""), "badge": sd.get("badge", "")}

    def context_menu(self, slot_item):
        return [
            {"id": "play_pause", "label": "⏯️ Play / Pause"},
            {"id": "stop_media", "label": "⏹️ Stopp"},
            {"id": "mute_toggle", "label": "🔇 Stummschalten"},
            {"id": "next_track", "label": "⏭️ Nächster Titel"},
            {"id": "prev_track", "label": "⏮️ Vorheriger Titel"},
            {"id": "switch_source", "label": "🎯 Medienquelle wechseln"},
        ]

    def on_menu_action(self, menu_id, slot_item, context=None):
        import os, json
        it = slot_item or {}
        env = dict(os.environ)
        rt = env.get("XDG_RUNTIME_DIR") or f"/run/user/{os.getuid()}"
        env.setdefault("XDG_RUNTIME_DIR", rt)
        if os.path.exists(f"{rt}/bus"): env.setdefault("DBUS_SESSION_BUS_ADDRESS", f"unix:path={rt}/bus")
        plr = str(it.get("target_player", "") or "").strip()
        if not plr:
            try: plr = str(json.load(open(os.path.expanduser("~/.config/litio-optionless/profiles.json"), encoding="utf-8")).get("media_player", "")).strip()
            except Exception: pass
        base = ["playerctl", f"--player={plr}"] if plr else ["playerctl"]
        cmd_map = {"play_pause": "play-pause", "stop_media": "stop", "next_track": "next", "prev_track": "previous"}
        if menu_id in cmd_map:
            subprocess.Popen(base + [cmd_map[menu_id]], env=env); return True
        if menu_id == "mute_toggle":
            subprocess.Popen(["pactl", "set-sink-mute", "@DEFAULT_SINK@", "toggle"]); return True
        if menu_id == "switch_source":
            try:
                plrs = [x.strip() for x in subprocess.check_output(["playerctl", "-l"], text=True).splitlines() if x.strip()]
                if plrs:
                    nxt = plrs[(plrs.index(plr) + 1) % len(plrs)] if plr in plrs else plrs[0]
                    it["target_player"] = nxt
            except Exception:
                pass
            return True
        return False
