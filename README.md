# Wagtail Forms

Lightweight utilities to collect and manage ad-hoc Django/Wagtail form submissions without requiring a form Page type. Provides a small model layer, admin views for browsing submissions, and a helpful `Form` base class with a `submit()` helper.

## Features

- Store arbitrary Django form submissions in a `FormSubmission` model
- Small `Form` model to group submissions by logical label
- `wagtail_forms.forms.Form` base class with a `submit(request=...)` convenience method
- Wagtail admin integrations for listing, inspecting, exporting and deleting submissions
- Templates for simple submission viewing and index pages (overrideable)

## Requirements

- Python 3.11+
- Django (compatible release for your project)
- Wagtail (compatible release for your project)

This project's `pyproject.toml` specifies `requires-python = ">=3.11"` — pick Django/Wagtail versions that match your site.

## Installation

Install from source (editable) for development:

```bash
pip install -e .
```

Then add the app to `INSTALLED_APPS` in your Django settings:

```py
INSTALLED_APPS = [
 # ...
 'wagtail_forms',
]
```

Include the URL patterns where appropriate (example for a site urls.py):

```py
from django.urls import include, path

urlpatterns = [
 # ...
 path('forms/', include('wagtail_forms.urls')),
]
```

Run migrations:

```bash
python manage.py migrate
```

## Quickstart

Create a Django form class that subclasses `wagtail_forms.forms.Form`. When the form is valid call its `submit()` method with the request to persist a submission and attach metadata (IP, user agent, referer, user):

```py
from django import forms
from wagtail_forms.forms import Form as WagtailForm

class ContactForm(WagtailForm):
 name = forms.CharField(max_length=255)
 email = forms.EmailField()
 message = forms.CharField(widget=forms.Textarea)

# In your view:
def contact_view(request):
 form = ContactForm(request.POST or None)
 if request.method == 'POST' and form.is_valid():
  fm = form.submit(request=request)
  # `fm` is or represents the stored `wagtail_forms.models.Form` instance
  # you can redirect or render a thanks page
```

The `submit()` helper will create or get a `Form` record using the class name as the label (or `_label` if set on the form class) and call the model's processing logic to create a `FormSubmission` row.

## Admin & Inspecting Submissions

The project exposes models `Form` and `FormSubmission`. In the Wagtail admin you get list views and an inspect view for individual submissions. `FormSubmission` includes helpful properties for:

- `form_data_humanized` — a cleaned representation of stored form data
- `form_data_json` — JSON representation of the submission
- parsed user-agent and derived `browser`/`device`
- `location` helper that attempts to resolve an IP to a city/country (when available)

There are also views and URL helpers to export submissions and delete them in bulk.

![Wagtail Admin Screenshot](https://raw.githubusercontent.com/dazzymlv/wagtail-forms/main/docs/screenshot-since-v0.1.0.png)

## Templates

Ship templates live under `wagtail_forms/templates/wtforms/`. You can override these in your project templates directory by providing templates with the same paths. Notable templates:

- `wtforms/index.html` — index/listing view
- `wtforms/submissions/view.html` — single submission inspect view

## Development

To work on the project locally:

```bash
git clone git@github.com:DazzyMlv/wagtail-forms.git
cd wagtail-forms
pip install -e . # OR uv
python manage.py migrate
python manage.py runserver
```

Run linting or tests if you add them to the project. There are currently no test runners included by default.

## Contributing

Contributions are welcome. Please open an issue to discuss larger changes before sending a pull request. Keep changes focused and include tests where appropriate.

## License

This project is released under the MIT License. See LICENSE for details.

## Contact / Support

Open issues on the repository for bugs or feature requests.
