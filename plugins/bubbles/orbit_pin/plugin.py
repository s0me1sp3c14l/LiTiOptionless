from bubble_plugins import BubblePlugin
class Plugin(BubblePlugin):
    def config_schema(self):
        return [{"key": "auto_dim_pinned", "type": "bool", "label": "Angepinnten Orbit bei Inaktivität leicht abdunkeln", "default": False}]
