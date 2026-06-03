from django.apps import AppConfig

class SignalsResearchConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'signals_research'

    def ready(self):
        import signals_research.signals
