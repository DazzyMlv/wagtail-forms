from django.contrib import messages
from django.shortcuts import redirect, render
from django.views import View

from wagtail_forms.models import Form

from .forms import ContactForm, SubscribeForm


class ContactView(View):
    template = 'website/pages/contact.html'

    def get(self, request):
        return render(request, self.template, {})

    def post(self, request, *args, **kwargs):
        form = ContactForm(request.POST)

        if form.is_valid():
            submission = Form.submit(
                request=request,
                label='Contact Us',
                form=form,
            )

            messages.success(request, 'Thanks! Your message has been received.')
        else:
            messages.error(request, 'Oops! Please correct the errors and try again.')
        return redirect(request.META.get('HTTP_REFERER', '/'))


class SubscribeView(View):
    def post(self, request, *args, **kwargs):
        form = SubscribeForm(request.POST)
        if form.is_valid():
            submission = form.submit(request=request)
            messages.success(request, 'Almost finished. Please check your email and verify.')
        else:
            messages.error(request, 'Oops. Something went wrong.')
        return redirect(request.META.get('HTTP_REFERER', '/'))
