from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class WTFormsAppConfig(AppConfig):
    name = 'wagtail_forms'
    label = 'wtforms'
    verbose_name = _('WT Forms')
    default_auto_field = 'django.db.models.AutoField'
