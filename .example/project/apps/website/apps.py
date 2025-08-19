from django.apps import AppConfig
from django.db.models.signals import post_migrate
from django.utils.translation import gettext_lazy as _

class WebsiteAppConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "project.apps.website"
    verbose_name = _("Website")
    verbose_name_plural = _("Websites")

    def ready(self):
        pass