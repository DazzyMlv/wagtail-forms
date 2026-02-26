from django import forms

from wagtail_forms.forms import Form


class ContactForm(forms.Form):
    name = forms.CharField(max_length=255)
    email = forms.EmailField()
    subject = forms.CharField(max_length=255)
    message = forms.CharField(widget=forms.Textarea)


class SubscribeForm(Form):
    _label = 'Subscribe'
    email = forms.EmailField(label='Email Address', required=True, help_text='Enter your email address to subscribe.')
