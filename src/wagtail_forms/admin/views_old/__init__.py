# from django.utils.translation import gettext_lazy as _
# from wagtail.admin.views.generic import CreateView, DeleteView, EditView, IndexView, InspectView
# from wagtail.admin.viewsets.base import ViewSetGroup
# from wagtail.admin.viewsets.chooser import ChooserViewSet
# from wagtail.admin.viewsets.model import ModelViewSet

# # from ..mixins import ParcelFormClassMixin, UserQuerySetMixin
# from ...models import Form


# # class ParcelIndexView(UserQuerySetMixin, IndexView):
# #     def get_queryset(self):
# #         """Return the base queryset, ensuring it has a default order to avoid pagination issues."""
# #         queryset = super().get_queryset()

# #         if not self.request.user.is_staff:  # type: ignore
# #             queryset = queryset.filter(created_by=self.request.user)
# #         return queryset


# # class ParcelInspectView(UserQuerySetMixin, InspectView):
# #     pass


# # class ParcelCreateView(ParcelFormClassMixin, CreateView):
# #     # form_class = ParcelAdminForm
# #     # def save_instance(self):
# #     #     """Called after the form is successfully validated - saves the object to the db."""
# #     #     if not self.form.instance.created_by:
# #     #         self.form.instance.created_by = self.request.user

# #     #     if not self.form.instance.owner:
# #     #         self.form.instance.owner = self.request.user

# #     #     return super().save_instance()

# #     def form_valid(self, form):
# #         form.instance.created_by = self.request.user
# #         form.instance.owner = self.request.user
# #         print(form.instance)
# #         return super().form_valid(form)

# #     def get_form(self):
# #         form = super().get_form()
# #         # Not for inline fields here – inline customization happens via InlinePanel
# #         # print(dir(form.formsets['events']))
# #         return form

# #     # def get_form_class(self):
# #     #     form_class = super().get_form_class()

# #     #     if form_class:
# #     #         settings = LogisticsSettings.load()

# #     #         # choices = {(x, x) for x in settings.get_shipment_types()}
# #     #         form_class.base_fields['shipment_type'].widget = forms.Select(choices=settings.shipment_types_choices)
# #     #         form_class.base_fields['piece_type'].widget = forms.Select(choices=settings.piece_types_choices)

# #     #         # print(form_class._meta.formsets['events']["fields"]form)
# #     #         # print(form_class.formsets['events']['bound_field_class'])
# #     #         events_form = form_class.formsets['events']
# #     #         # print(dir(events_form.form))
# #     #         events_form.form.base_fields['status'].widget = forms.Select(choices=settings.shipment_statuses_choices)
# #     #         events_form.form.base_fields['shipment_mode'].widget = forms.Select(
# #     #             choices=settings.shipping_methods_choices
# #     #         )
# #     #         events_form.form.base_fields['courier'].widget = forms.Select(choices=settings.shipment_couriers_choices)
# #     #         # print(events_form.form.base_fields['status'])
# #     #         # print(dir(form_class.formsets['events']['bound_field_class']))
# #     #         # print(dir(form_class.formsets['events']['base_fields']))
# #     #         # extra_forms
# #     #     return form_class


# # class ParcelDeleteView(UserQuerySetMixin, DeleteView):
# #     pass
# #     # def get(self, request, *args, **kwargs):
# #     #     print(f"User: {request.user}")
# #     # form_class = ParcelAdminForm
# #     # fields = "__all__"
# #     # def get_queryset(self):
# #     #     """Return the base queryset, ensuring it has a default order to avoid pagination issues."""
# #     #     queryset = super().get_queryset()

# #     #     if not self.request.user.is_staff:  # type: ignore
# #     #         return queryset

# #     #     return queryset.filter(created_by=self.request.user)

# #     # def has_permission(self):
# #     #     print("Hello")
# #     #     user = self.request.user
# #     #     return user.has_perm('polls.can_open') or user.has_perm('polls.can_edit')

# #     # def get_object(self, queryset=None):
# #     #     # # SingleObjectMixin.get_object looks for the unquoted pk in self.kwargs,
# #     #     # # so we need to write it back there.
# #     #     # self.kwargs[self.pk_url_kwarg] = self.object_pk
# #     #     # return super().get_object(queryset)
# #     #     print(f"User: {self.request.user}")

# #     # return super().get_object(queryset)


# # class ParcelEditView(UserQuerySetMixin, ParcelFormClassMixin, EditView):
# #     # form_class = ParcelAdminForm

# #     def get(self, request, *args, **kwargs):
# #         # self.object = self.get_object()
# #         # return super().get(request, *args, **kwargs)
# #         self.object = self.get_object()
# #         # print(self.model.objects.all())
# #         # print(self.response_class)
# #         return super().get(request, *args, **kwargs)

# #     # def post(self, request, *args, **kwargs):
# #     #     self.object = self.get_object()
# #     #     return super().post(request, *args, **kwargs)

# #     def get_object(self, queryset=None):
# #         # # SingleObjectMixin.get_object looks for the unquoted pk in self.kwargs,
# #         # # so we need to write it back there.
# #         # self.kwargs[self.pk_url_kwarg] = self.object_pk
# #         # return super().get_object(queryset)

# #         return super().get_object(queryset)

# #     def get_form_kwargs(self):
# #         kwargs = super().get_form_kwargs()
# #         instance: Parcel | None = kwargs.get('instance')
# #         if instance:
# #             # instance.shipment_type.widget = forms.Select(choices=[(x, x) for x in settings.get_shipment_types()])
# #             # instance.shipment_type = "express"
# #             # del instance.shipment_type
# #             pass

# #             # print(instance._meta.fields["shipment_type"])

# #             # kwargs["instance"] = instance

# #         # if self.request.method == "POST":
# #         #     data = kwargs.get("data").copy()
# #         #     data["some_field"] = "Injected via get_form_kwargs"
# #         #     kwargs["data"] = data
# #         return kwargs

# #     # def get_form_class(self):
# #     #     form_class = super().get_form_class()

# #     #     # if form_class:
# #     #     #     settings = LogisticsSettings.load()
# #     #     #     form_class.base_fields['shipment_type'].widget = forms.Select(choices=settings.shipment_types_choices)
# #     #     #     form_class.base_fields['piece_type'].widget = forms.Select(choices=settings.piece_types_choices)
        
# #     #     if form_class:
# #     #         settings = LogisticsSettings.load()

# #     #         # choices = {(x, x) for x in settings.get_shipment_types()}
# #     #         form_class.base_fields['shipment_type'].widget = forms.Select(choices=settings.shipment_types_choices)
# #     #         form_class.base_fields['piece_type'].widget = forms.Select(choices=settings.piece_types_choices)

# #     #         # print(form_class._meta.formsets['events']["fields"]form)
# #     #         # print(form_class.formsets['events']['bound_field_class'])
# #     #         events_form = form_class.formsets['events']
# #     #         # print(dir(events_form.form))
# #     #         events_form.form.base_fields['status'].widget = forms.Select(choices=settings.shipment_statuses_choices)
# #     #         events_form.form.base_fields['shipment_mode'].widget = forms.Select(
# #     #             choices=settings.shipping_methods_choices
# #     #         )
# #     #         events_form.form.base_fields['courier'].widget = forms.Select(choices=settings.shipment_couriers_choices)
# #     #         # print(events_form.form.base_fields['status'])
# #     #         # print(dir(form_class.formsets['events']['bound_field_class']))
# #     #         # print(dir(form_class.formsets['events']['base_fields']))
# #     #         # extra_forms

# #     #     return form_class

# #     # def save_instance(self):
# #     #     """Called after the form is successfully validated - saves the object to the db."""
# #     #     if not self.form.instance.created_by:
# #     #         self.form.instance.created_by = self.request.user

# #     #     if not self.form.instance.owner:
# #     #         self.form.instance.owner = self.request.user

# #     #     return super().save_instance()

# #     def form_valid(self, form):
# #         form.instance.created_by = self.request.user
# #         form.instance.owner = self.request.user
# #         return super().form_valid(form)

# #     def dispatch(self, request, *args, **kwargs):
# #         """Dispatch to the right HTTPS method."""
# #         return super().dispatch(request, *args, **kwargs)

# #     # def get_queryset(self):
# #     #     """Return the base queryset, ensuring it has a default order to avoid pagination issues."""
# #     #     queryset = super().get_queryset()

# #     #     if not self.request.user.is_staff:  # type: ignore
# #     #         queryset = queryset.filter(created_by=self.request.user)
# #     #     return queryset


# class FormViewSet(ModelViewSet):

#     model = Form
#     menu_label = _('Forms')  # type: ignore
#     menu_name = 'fforms'
#     name = 'fforms'  # type: ignore
#     # menu_label = _('WPCargo Track & Trace')  # type: ignore
#     # menu_label = _('Parcel Panel')  # type: ignore
#     add_to_admin_menu = True
#     # add_to_reference_index = True
#     icon = 'form'
#     form_fields = [
#         'name',
#         'slug',
#     ]


#     # exclude_form_fields = ['created_by']
#     list_display = [
#         'name',
        
#     ]  # type: ignore
#     list_filter = [
#         'name',
#     ]  # type: ignore

    
#     # copy_view_enabled = False
#     # inspect_view_enabled = True

#     # index_view_class = ParcelIndexView
#     # add_view_class = ParcelCreateView
#     # edit_view_class = ParcelEditView
#     # delete_view_class = ParcelDeleteView
#     # # history_view_class = history.HistoryView
#     # # usage_view_class = usage.UsageView
#     # # copy_view_class = generic.CopyView
#     # inspect_view_class = ParcelInspectView


# # class ParcelChooserViewSet(ChooserViewSet):
# #     model = 'tracking.Parcel'

# #     icon = 'tracking-box-seam-fill'
# #     choose_one_text = 'Choose a parcel'
# #     choose_another_text = 'Choose another parcel'
# #     edit_item_text = 'Edit this parcel'
# #     form_fields = [
# #         'origin',
# #         'destination',
# #     ]

