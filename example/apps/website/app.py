from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class WebsiteAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'example.apps.website'
    verbose_name = _('Website')
    verbose_name_plural = _('Websites')

    def ready(self):
        pass
