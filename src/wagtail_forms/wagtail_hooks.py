<<<<<<< HEAD
from wagtail import hooks

from .views import FormViewSet, SubmissionViewSet


@hooks.register("register_admin_viewset")  # type: ignore
=======
# from pathlib import Path

# from django.utils.translation import gettext_lazy as _
# from wagtail import hooks
# from wagtail.log_actions import LogFormatter

# from .admin.views import FormViewSet


# @hooks.register('register_admin_viewset')  # type: ignore
# def register_admin_viewset():

#     return [
#         FormViewSet(),
#     ]

# print("Registing")

# <project>/wagtail_hooks.py

from django.urls import path, reverse
from wagtail import hooks
# from wagtail.admin.menu import AdminOnlyMenuItem

from .views import FormViewSet, SubmissionViewSet
# from wagtail.snippets.bulk_actions.snippet_bulk_action import SnippetBulkAction

# from wagtail.admin.views.bulk_action import BulkAction
# from django.utils.translation import gettext_lazy as _


@hooks.register('register_admin_viewset')
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
def register_viewset():
    return [
        FormViewSet(),
        SubmissionViewSet(),
    ]
<<<<<<< HEAD
=======


# @hooks.register('register_bulk_action')
# class CustomSnippetBulkAction(BulkAction):
#     display_name = _("Delete")
#     aria_label = _("Delete selected objects")
#     action_type = "delete"
#     template_name = "/path/to/confirm_bulk_delete.html"
#     # models = [SnippetA, SnippetB]
#     models = [FormViewSet, SubmissionViewSet]

#     @classmethod
#     def execute_action(cls, objects, **kwargs):
#         # for obj in objects:
#         #     do_something(obj)
#         # return num_parent_objects, num_child_objects  # return the count of updated objects
#         pass

# @hooks.register('register_bulk_action')
# class CustomDeleteBulkAction(BulkAction):
#     # display_name = _("Delete")
#     # aria_label = _("Delete selected objects")
#     # action_type = "delete"
#     # template_name = "/path/to/confirm_bulk_delete.html"
#     models = [...]

#     # @classmethod
#     # def execute_action(cls, objects, **kwargs):
#     #     for obj in objects:
#     #         do_something(obj)
#     #     return num_parent_objects, num_child_objects  # return the count of updated objects

# @hooks.register('register_admin_menu_item')
# def register_hide_admin_report_menu_item():
#     return AdminOnlyMenuItem(
#         FormView.menu_label,
#         reverse(FormView.index_url_name),
#         icon_name=FormView.header_icon,
#         order=700,
#     )


# @hooks.register('register_admin_urls')
# def register_hide_admin_report_url():
#     return [
#         path(
#             'fforms/',
#             FormView.as_view(),
#             name=FormView.index_url_name,
#         ),
#         path(
#             'fforms/results/',
#             FormView.as_view(results_only=True),
#             name=FormView.results_url_name,
#         ),
#     ]
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
