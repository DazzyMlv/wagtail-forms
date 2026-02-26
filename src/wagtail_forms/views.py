import datetime
<<<<<<< HEAD
from django.contrib.admin.utils import quote
from django.urls import include, path, reverse
from django.utils.functional import cached_property
from django.utils.translation import gettext_lazy as _
from wagtail.admin.ui.tables import (
    TitleColumn,
)
=======

from django.contrib.admin.utils import quote
from django.http import Http404
from django.urls import include, path, reverse
from django.utils.functional import cached_property
from django.utils.translation import gettext_lazy as _
from django.views import View
from wagtail.admin.ui.tables import TitleColumn
from wagtail.admin.views.generic import (
    EditView,
    IndexView,
    InspectView,
)
from wagtail.admin.viewsets.model import ModelViewSet
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
from wagtail.admin.widgets.button import (
    Button,
    ButtonWithDropdown,
    HeaderButton,
    ListingButton,
)
<<<<<<< HEAD
from wagtail.admin.views.generic import EditView, IndexView, InspectView
from wagtail.admin.viewsets.model import ModelViewSet
from .models import Form, FormSubmission
from django.views import View
from django.http import Http404
=======

from .models import Form, FormSubmission

# from wagtail.contrib.forms.views.get_submissions_list_view
# class NotFoundView(View):
#     def get(self, request, *args, **kwargs):
#         raise Http404()

#     def post(self, request, *args, **kwargs):
#         raise Http404()

#     def put(self, request, *args, **kwargs):
#         raise Http404()

#     def delete(self, request, *args, **kwargs):
#         raise Http404()


# class NotFoundView(IndexView):
#     def get(self, request, *args, **kwargs):
#         raise Http404()

#     def post(self, request, *args, **kwargs):
#         raise Http404()

#     def put(self, request, *args, **kwargs):
#         raise Http404()

#     def delete(self, request, *args, **kwargs):
#         raise Http404()
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc


class NotFoundView(View):
    def dispatch(self, request, *args, **kwargs):
<<<<<<< HEAD
=======
        # return HttpResponseNotFound("Page not found")
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        raise Http404()


class SubmissionIndexView(IndexView):
<<<<<<< HEAD
    page_title = "Submissions"
    list_export = [
        "pk",
        "form",
        "submitted_at",
        "ip_address",
        "referer",
        "user_agent",
        "form_data_json",
    ]

    export_headings = {
        "pk": _("ID"),
        "form": _("Form"),
        "submitted_at": _("Submitted At"),
        "ip_address": _("IP Address"),
        "referer": _("Referer"),
        "user_agent": _("User Agent"),
        "form_data_json": _("Data"),
=======
    page_title = 'Submissions'
    # page_subtitle = 'WT Forms Submissions'
    # icon = 'form'
    list_export = [
        'pk',
        'form',
        'submitted_at',
        'ip_address',
        'referer',
        'user_agent',
        'form_data_json',
    ]

    export_headings = {
        'pk': _('ID'),
        'form': _('Form'),
        'submitted_at': _('Submitted At'),
        'ip_address': _('IP Address'),
        'referer': _('Referer'),
        'user_agent': _('User Agent'),
        'form_data_json': _('Data'),
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
    }

    @cached_property
    def header_buttons(self):
        buttons = []
<<<<<<< HEAD
=======
        # more_buttons = []
        # more_buttons.append(
        #     ListingButton(
        #         _('Edit'),
        #         url='https://google.com',
        #         icon_name='edit',
        #         attrs={'aria-label': _("Edit '%(title)s'") % {'title': str(instance)}},
        #         priority=10,
        #     )
        # )

        # buttons.append(
        #     ButtonWithDropdown(
        #         buttons=more_buttons,
        #         icon_name='dots-horizontal',
        #         attrs={
        #             'aria-label': _("More options for '%(title)s'") % {'title': str(instance)},
        #         },
        #     )
        # )
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc

        return buttons

    def setup(self, request, *args, **kwargs):
        super().setup(request, *args, **kwargs)
<<<<<<< HEAD
        self.form_id = kwargs.get("form_id", None)

    def dispatch(self, request, *args, **kwargs):
=======
        # print(f'SubmissionIndexView setup called with args: {args}, kwargs: {kwargs}')
        # self.form = request.GET.get('clear_report')
        self.form_id = kwargs.get('form_id', None)

    def dispatch(self, request, *args, **kwargs):
        # print(*args)
        # print(f'SubmissionIndexView dispatch called with args: {args}, kwargs: {kwargs}')
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        return super().dispatch(request, *args, **kwargs)

    def get_filename(self):
        filename = super().get_filename()
        return f'{filename}-{datetime.datetime.today().strftime("%Y-%m-%d_%H-%M-%S")}'

<<<<<<< HEAD
=======
    # def get_title_column_url(self, instance):
    #     return self.get_submission_url(instance)

>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
    def _get_title_column(self, field_name, column_class=TitleColumn, **kwargs):
        column_class = self._get_title_column_class(column_class)

        def get_url(instance):
            """Return the URL for the instance, either edit or inspect."""
            return self.get_inspect_url(instance)

        if not self.model:
            return column_class(
<<<<<<< HEAD
                "name",  # type: ignore
                label=_("Name"),
=======
                'name',  # type: ignore
                label=_('Name'),
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
                accessor=str,
                get_url=get_url,
            )
        return self._get_custom_column(field_name, column_class, get_url=get_url, **kwargs)  # type: ignore

    def get_list_more_buttons(self, instance):
        buttons = []

        if inspect_url := self.get_inspect_url(instance):
            buttons.append(
                ListingButton(
<<<<<<< HEAD
                    _("View"),
                    url=inspect_url,
                    icon_name="view",
                    attrs={
                        "aria-label": _("View '%(title)s'") % {"title": str(instance)}
                    },
=======
                    _('View'),
                    url=inspect_url,
                    icon_name='view',
                    attrs={'aria-label': _("View '%(title)s'") % {'title': str(instance)}},
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
                    priority=20,
                )
            )
        if delete_url := self.get_delete_url(instance):
            buttons.append(
                ListingButton(
<<<<<<< HEAD
                    _("Delete"),
                    url=delete_url,
                    icon_name="bin",
                    attrs={
                        "aria-label": _("Delete '%(title)s'") % {"title": str(instance)}
                    },
=======
                    _('Delete'),
                    url=delete_url,
                    icon_name='bin',
                    attrs={'aria-label': _("Delete '%(title)s'") % {'title': str(instance)}},
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
                    priority=30,
                )
            )
        return buttons

    def get_list_buttons(self, instance):
        more_buttons = self.get_list_more_buttons(instance)
        buttons = []
        if more_buttons:
            buttons.append(
                ButtonWithDropdown(
                    buttons=more_buttons,
<<<<<<< HEAD
                    icon_name="dots-horizontal",
                    attrs={
                        "aria-label": _("More options for '%(title)s'")
                        % {"title": str(instance)},
=======
                    icon_name='dots-horizontal',
                    attrs={
                        'aria-label': _("More options for '%(title)s'") % {'title': str(instance)},
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
                    },
                )
            )
        return buttons

    def get_breadcrumbs_items(self):
        return self.breadcrumbs_items + [
            {
<<<<<<< HEAD
                "url": reverse("wtforms:index"),
                "label": _("Forms"),
            },
            {
                "url": "",
                "label": self.get_page_title(),
                "sublabel": self.get_page_subtitle(),
=======
                'url': reverse('wtforms:index'),
                'label': _('Forms'),
            },
            {
                'url': '',
                'label': self.get_page_title(),
                'sublabel': self.get_page_subtitle(),
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            },
        ]

    def get_edit_url(self):
        return None

    def get_add_url(self):
        return None

<<<<<<< HEAD
=======
    # def get_index_results_url(self):
    #     return None

>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
    def get_queryset(self):
        """Return the base queryset, ensuring it has a default order to avoid pagination issues."""
        queryset = super().get_queryset()

        if self.form_id:
            fm = Form.objects.filter(id=self.form_id)
<<<<<<< HEAD
            if not fm:
                raise Http404(_("Form with ID '%s' does not exist.") % self.form_id)
=======
            # if not fm.exists():
            if not fm:
                raise Http404(_("Form with ID '%s' does not exist.") % self.form_id)
            # queryset = queryset.filter(form__id=self.form_id)
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            queryset = queryset.filter(form=self.form_id)
        if not self.request.user.is_staff:
            queryset = queryset.filter(created_by=self.request.user)
        return queryset

    def get_context_data(self, *args, **kwargs):
        context = super().get_context_data(*args, **kwargs)

<<<<<<< HEAD
=======
        # try:
        #     id_index = context['view'].list_display.index('id')
        # except ValueError:
        #     id_index = None

        # # if id_index is not None:
        # #     # print(f"ID index found: {id_index}")
        # #     # context['view'].list_display[id_index] = 'id'
        # #     context['view'].list_display[id_index] = Column(
        # #         'id',
        # #         label=_('ID'),
        # #         accessor='pk',
        # #         width='10%',
        # #         sort_key='pk',
        # #     )
        # # else:
        # #     # print("ID index not found")
        # #     pass
        # if id_index is not None:
        #     context['view'].list_display.pop(id_index)

        # print(context['view'].list_display)

>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        return context


class SubmissionInspectView(InspectView):
<<<<<<< HEAD
    template_name = "wtforms/submissions/view.html"
    page_title = _("Entry")
=======
    # template_name = "wagtailadmin/generic/inspect.html"
    template_name = 'wtforms/submissions/view.html'
    page_title = _('Entry')
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc

    @cached_property
    def header_buttons(self):
        buttons = []

        buttons.append(
            HeaderButton(
<<<<<<< HEAD
                label=_("Submissions"),
                url=reverse(
                    "wtforms:submissions:index",
                    query={"form": quote(self.object.form.pk)},
                ),
                icon_name="view",
=======
                label=_('Submissions'),
                url=reverse('wtforms:submissions:index', query={'form': quote(self.object.form.pk)}),
                icon_name='view',
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            )
        )
        return buttons

    @cached_property
    def header_more_buttons(self):
        buttons = []

        if delete_url := self.get_delete_url():
<<<<<<< HEAD
            buttons.append(
                Button(_("Delete"), url=delete_url, icon_name="bin", priority=20)
            )
=======
            buttons.append(Button(_('Delete'), url=delete_url, icon_name='bin', priority=20))
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        return buttons

    def get_object(self, queryset=None):
        obj = super().get_object(queryset=queryset)
        if obj.is_read is False:
            obj.is_read = True
<<<<<<< HEAD
            obj.save(update_fields=["is_read"])
=======
            obj.save(update_fields=['is_read'])
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        return obj

    def get_page_subtitle(self):
        return f"#{self.object.pk}"

    def get_breadcrumbs_items(self):
        return self.breadcrumbs_items + [
            {
<<<<<<< HEAD
                "url": reverse("wtforms:index"),
                "label": _("Forms"),
            },
            {
                "url": reverse("wtforms:submissions:index"),
                "label": _("Submissions"),
            },
            {
                "url": reverse(
                    "wtforms:submissions:index",
                    query={"form": quote(self.object.form.pk)},
                ),
                "label": self.object.form,
            },
            {
                "url": "",
                "label": self.get_page_title(),
                "sublabel": self.get_page_subtitle(),
=======
                'url': reverse('wtforms:index'),
                'label': _('Forms'),
            },
            {
                'url': reverse('wtforms:submissions:index'),
                'label': _('Submissions'),
            },
            {
                'url': reverse('wtforms:submissions:index', query={'form': quote(self.object.form.pk)}),
                'label': self.object.form,
            },
            {
                'url': '',
                'label': self.get_page_title(),
                'sublabel': self.get_page_subtitle(),
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            },
        ]

    def get_edit_url(self):
        return None  # Not implemented, as per original code


class SubmissionViewSet(ModelViewSet):
    model = FormSubmission
<<<<<<< HEAD
    page_title = _("Submissions")
    icon = "form"
=======
    page_title = _('Submissions')
    icon = 'form'
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
    copy_view_enabled = False
    inspect_view_enabled = True
    index_view_class = SubmissionIndexView
    inspect_view_class = SubmissionInspectView
<<<<<<< HEAD
    form_fields = ["ip_address", "user_agent", "referer"]

    @cached_property
    def name(self) -> str:
        return "wtforms/submissions"
=======
    # add_view_class = NotFoundView
    form_fields = ['ip_address', 'user_agent', 'referer']

    # @cached_property
    # def add_view_class(self):
    #     return 'fforms/submissions'

    @cached_property
    def name(self) -> str:
        return 'wtforms/submissions'
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc

    @cached_property
    def list_display(self) -> list[str]:
        fields = [
            # '__str__',
<<<<<<< HEAD
            "id",
            "form",
            "is_read",
            "ip_address",
            "referer",
            "browser",
            "device",
            "submitted_at",
=======
            'id',
            'submitted_at',
            'form',
            'is_read',
            'ip_address',
            'referer',
            'browser',
            'device',
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            # Column(
            #     'user_agent',
            #     label=_('User Agent'),
            #     accessor='user_agent',
            #     width='20%',
            #     # sort_key='submissions',
            # ),
        ]

<<<<<<< HEAD
=======
        # if self.form_id:
        #     fields.insert(0, 'form')
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        return fields

    @cached_property
    def list_filter(self) -> list[str]:
        return [
<<<<<<< HEAD
            "form",
            "is_read",
            "ip_address",
            "referer",
            "user_agent",
            "submitted_at",
=======
            'form',
            'submitted_at',
            'is_read',
            'ip_address',
            'referer',
            'user_agent',
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            # 'submissions__form_data__icontains',
        ]

    @cached_property
    def search_fields(self) -> list[str]:
        return [
<<<<<<< HEAD
            "form__label",
            "form__id",
            "submitted_at",
            "ip_address",
            "referer",
            "user_agent",
            "form_data",
        ]

    def get_urlpatterns(self) -> list:
        urlpatterns = [
            path("", self.index_view, name="index"),
            path("results/", self.index_results_view, name="index_results"),
            # path('new/', NotFoundView.as_view(), name='add'),
            # path('<str:form_id>/', self.index_view, name='index_specific'),
            path("view/<str:pk>/", self.inspect_view, name="inspect"),
            path("delete/<str:pk>/", self.delete_view, name="delete"),
=======
            'form__label',
            'form__id',
            'submitted_at',
            'ip_address',
            'referer',
            'user_agent',
            'form_data',
        ]

    def get_urlpatterns(self) -> list:
        # urlpatterns = super().get_urlpatterns()
        urlpatterns = [
            path('', self.index_view, name='index'),
            path('results/', self.index_results_view, name='index_results'),
            # path('new/', NotFoundView.as_view(), name='add'),
            # path('<str:form_id>/', self.index_view, name='index_specific'),
            path('view/<str:pk>/', self.inspect_view, name='inspect'),
            path('delete/<str:pk>/', self.delete_view, name='delete'),
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            # path('edit/<str:pk>/', NotFoundView.as_view(), name='edit'),
            # path('history/<str:pk>/', NotFoundView.as_view(), name='history'),
            # path('history-results/<str:pk>/', NotFoundView.as_view(), name='history_results'),
            # path('usage/<str:pk>/', NotFoundView.as_view(), name='usage'),
        ]

        return urlpatterns


<<<<<<< HEAD
class FormIndexView(IndexView):
    submission_url_name = "wtforms:submissions:index"
=======
# class SubmissionView(ModelViewSet):
#     form_fields = ['ip_address', 'user_agent', 'referer']
#     model = FormSubmission


class FormIndexView(IndexView):
    # submission_url_name = 'wtforms:submissions:index_specific'
    submission_url_name = 'wtforms:submissions:index'
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc

    @cached_property
    def header_buttons(self):
        buttons = super().header_buttons

        buttons.append(
            HeaderButton(
<<<<<<< HEAD
                label=_("Submissions"),
                url=reverse("wtforms:submissions:index"),
                icon_name="view",
=======
                label=_('Submissions'),
                url=reverse('wtforms:submissions:index'),
                icon_name='view',
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            )
        )
        return buttons

<<<<<<< HEAD
    def get_submission_url(self, instance):
        query = {
            "form": quote(instance.pk),
        }
        return reverse(self.submission_url_name, query=query)

=======
    # def get_object_list_display_url(self, instance):
    #     # Create link to the SubmissionsViewSet, filtered by form
    #     url = reverse("wagtailadmin_view:submission_index")  # adjust if renamed
    #     return f"{url}?form__id__exact={instance.pk}"

    def get_submission_url(self, instance):
        # if self.edit_url_name and self.user_has_permission("change"):
        #     return reverse(self.submission_url_name, args=(quote(instance.pk),))
        # return reverse(self.submission_url_name, args=(quote(instance.pk),))
        query = {
            'form': quote(instance.pk),
        }
        return reverse(self.submission_url_name, query=query)

    # def get_title_column_url(self, instance):
    #     return self.get_submission_url(instance)

    # def _get_title_column(self, field_name, column_class=TitleColumn, **kwargs):
    #     column_class = self._get_title_column_class(column_class)

    #     def get_url(instance):
    #         """Return the URL for the instance, either edit or inspect."""
    #         if submission_url := self.get_title_column_url(instance):
    #             return submission_url
    #         return self.get_inspect_url(instance)

    #     if not self.model:
    #         return column_class(
    #             'name',  # type: ignore
    #             label=_('Name'),
    #             accessor=str,
    #             get_url=get_url,
    #         )
    #     return self._get_custom_column(field_name, column_class, get_url=get_url, **kwargs)  # type: ignore

>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
    def get_list_more_buttons(self, instance):
        buttons = super().get_list_more_buttons(instance)

        buttons.append(
            ListingButton(
<<<<<<< HEAD
                _("Submissions"),
                url=self.get_submission_url(instance),
                icon_name="view",
                attrs={
                    "aria-label": _("Submissions '%(title)s'")
                    % {"title": str(instance)}
                },
=======
                _('Submissions'),
                url=self.get_submission_url(instance),
                icon_name='view',
                attrs={'aria-label': _("Submissions '%(title)s'") % {'title': str(instance)}},
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
                priority=5,
            )
        )

        return buttons

    def get_queryset(self):
        """Return the base queryset, ensuring it has a default order to avoid pagination issues."""
        queryset = super().get_queryset()

        if not self.request.user.is_staff:
            queryset = queryset.filter(created_by=self.request.user)
        return queryset


class FormEditView(EditView):
<<<<<<< HEAD
    submission_url_name = "wtforms:submissions:index"
=======
    submission_url_name = 'wtforms:submissions:index'
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc

    @cached_property
    def header_buttons(self):
        buttons = []

        buttons.append(
            HeaderButton(
<<<<<<< HEAD
                label=_("Submissions"),
                url=reverse(
                    "wtforms:submissions:index", query={"form": quote(self.object.pk)}
                ),
                icon_name="view",
=======
                label=_('Submissions'),
                url=reverse('wtforms:submissions:index', query={'form': quote(self.object.pk)}),
                icon_name='view',
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            )
        )
        return buttons

    @cached_property
    def header_more_buttons(self):
        buttons = super().header_more_buttons
        buttons.append(
            Button(
<<<<<<< HEAD
                _("Submissions"),
                url=self.get_submission_url(),
                icon_name="view",
                attrs={
                    "aria-label": _("Submissions '%(title)s'")
                    % {"title": str(self.object)}
                },
=======
                _('Submissions'),
                url=self.get_submission_url(),
                icon_name='view',
                attrs={'aria-label': _("Submissions '%(title)s'") % {'title': str(self.object)}},
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
                priority=5,
            )
        )

        return buttons

    def get_submission_url(self):
        query = {
<<<<<<< HEAD
            "form": quote(self.object.pk),
=======
            'form': quote(self.object.pk),
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        }
        return reverse(self.submission_url_name, query=query)


<<<<<<< HEAD
class FormViewSet(ModelViewSet):
    model = Form
    page_title = "Forms"
    page_subtitle = "WT Forms"
=======
# class ActionButtonColumn(ButtonsColumnMixin, TitleColumn):
#     """
#     Custom column for action buttons in the listing view.
#     This allows for custom buttons to be added to the listing view.
#     """

#     def __init__(self, buttons: Iterable[Button], *args, **kwargs):
#         self.label = kwargs.pop("label", _("Action"))
#         self.buttons = buttons

#         super().__init__(
#             f"_listing_button_{self.label}",
#             *args,
#             label=self.label,
#             # sort_key=self.sort_key,
#             **kwargs,
#         )

#     # def get_buttons(self, instance, parent_context):
#     #     print(f"ActionButtonColumn get_buttons called with instance: {instance}, parent_context: {parent_context}")
#     #     return super().get_buttons(instance, parent_context)


class FormViewSet(ModelViewSet):
    model = Form
    page_title = 'Forms'
    page_subtitle = 'WT Forms'
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
    paginate_by = 10
    # menu_name = 'wtforms'
    add_to_admin_menu = True
    add_to_reference_index = True
<<<<<<< HEAD
    icon = "form"
    form_fields = ["label"]
    index_view_class = FormIndexView
    edit_view_class = FormEditView
    submission_view_class = SubmissionViewSet
    submission_url_name = "wtforms:submissions:index"

    @cached_property
    def name(self) -> str:
        return "wtforms"

    @cached_property
    def menu_label(self) -> str:
        return _("WT Forms")
=======
    icon = 'form'
    form_fields = ['label']
    index_view_class = FormIndexView
    edit_view_class = FormEditView
    submission_view_class = SubmissionViewSet
    submission_url_name = 'wtforms:submissions:index'

    @cached_property
    def name(self) -> str:
        return 'wtforms'

    @cached_property
    def menu_label(self) -> str:
        return _('WT Forms')
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc

    @cached_property
    def list_display(self) -> list:
        return [
<<<<<<< HEAD
            # 'label',
            TitleColumn(
                name="label",
                get_url=self.get_submission_url,
                label=_("Form"),
                accessor="label",
            ),
            TitleColumn(
                name="submissions_count",
                get_url=self.get_submission_url,
                label=_("Submissions"),
                accessor="submissions_count",
                width="50%",
=======
            'label',
            # ActionButtonColumn(
            #     buttons=self.get_list_buttons,
            #     # buttons=[
            #     #     Button(
            #     #         _('Submissions'),
            #     #         url=self.submission_view.get_url('index_specific', form_id='{{ pk }}'),
            #     #         icon_name='view',
            #     #         attrs={'aria-label': _("View submissions for '%(title)s'") % {'title': '{{ label }}'}},
            #     #     ),
            #     # ],
            #     name='label',
            #     url_name='wtforms:edit',
            #     accessor='label',
            #     label=_('Form'),
            # ),
            TitleColumn(
                name='submissions_count',
                get_url=self.get_submission_url,
                label=_('Submissions'),
                accessor='submissions_count',
                width='50%',
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            ),
        ]

    @cached_property
    def list_filter(self) -> list[str]:
        return [
<<<<<<< HEAD
            "label",
=======
            'label',
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        ]

    @cached_property
    def search_fields(self) -> list[str]:
        return [
<<<<<<< HEAD
            "label",
=======
            'label',
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        ]

    @property
    def submission_view(self):
<<<<<<< HEAD
        return self.construct_view(
            self.submission_view_class, **self.get_submission_view_kwargs()
        )

    def get_submission_url(self, instance):
        query = {
            "form": quote(instance.pk),
=======
        return self.construct_view(self.submission_view_class, **self.get_submission_view_kwargs())

    def get_submission_url(self, instance):
        query = {
            'form': quote(instance.pk),
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        }
        return reverse(self.submission_url_name, query=query)

    def get_submission_view_kwargs(self, **kwargs):
        view_kwargs = {
<<<<<<< HEAD
=======
            # "template_name": self.index_template_name,
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
            **kwargs,
        }

        return view_kwargs

    def get_urlpatterns(self):
        urlpatterns = super().get_urlpatterns()
<<<<<<< HEAD
        urlpatterns += [
            path(
                "submissions/",
                include(
                    (self.submission_view_class().get_urlpatterns(), "wagtail_forms"),
                    namespace="submissions",
                ),
            ),
=======
        # submission_view = self.submission_view_class()
        urlpatterns += [
            # path("submissions/<str:pk>/", self.submission_view, name="submissions"),
            path(
                'submissions/',
                include(
                    (self.submission_view_class().get_urlpatterns(), 'wagtail_forms'),
                    namespace='submissions',
                ),
            ),
            # path("submissions/<str:pk>/", include(submission_view.get_urlpatterns())),
            # path(
            #     'fforms/',
            #     self.as_view(),
            #     name=self.index_url_name,
            # ),
            # path(
            #     'fforms/results/',
            #     self.as_view(results_only=True),
            #     name=self.results_url_name,
            # ),
>>>>>>> 71f4d8b163fdc7ab61b1e914cab402831e3a8acc
        ]

        return urlpatterns
