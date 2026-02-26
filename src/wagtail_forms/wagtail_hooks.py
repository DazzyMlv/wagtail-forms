from wagtail import hooks

from .views import FormViewSet, SubmissionViewSet


@hooks.register("register_admin_viewset")  # type: ignore
def register_viewset():
    return [
        FormViewSet(),
        SubmissionViewSet(),
    ]
