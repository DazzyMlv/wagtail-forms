from wagtail import hooks

from .views import FormViewSet, SubmissionViewSet


@hooks.register('register_admin_viewset')
def register_viewset():
    return [
        FormViewSet(),
        SubmissionViewSet(),
    ]
