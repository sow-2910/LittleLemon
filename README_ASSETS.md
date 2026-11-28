# Little Lemon — Static routes lab assets (adapted for the course steps)

Source: user-provided "Static-routes-assets.zip". The original ZIP contains `logo.png` and not `LittleLemon.png`.

## Contents
- `templates/index.html`: the supplied full homepage template, adjusted to reference the app-scoped static paths.
- `restaurant/static/restaurant/css/style.css`
- `restaurant/static/restaurant/img/`: all provided images.

## How to use
From the Git repository directory containing `manage.py`, extract this ZIP. It supplies templates and assets only; it DOES NOT overwrite `settings.py`, `views.py`, or `urls.py`.

1. In `littlelemon/settings.py`: check `restaurant` in `INSTALLED_APPS`, `django.contrib.staticfiles` enabled, and `TEMPLATES[0]['DIRS']` includes `BASE_DIR / 'templates'`.
2. In `restaurant/views.py`: add:

       from django.shortcuts import render

       def index(request):
           return render(request, 'index.html', {})

3. Create `restaurant/urls.py`:

       from django.urls import path
       from . import views

       urlpatterns = [
           path('', views.index, name='index'),
       ]

4. In `littlelemon/urls.py`: include `path('restaurant/', include('restaurant.urls'))` in `urlpatterns`; import `include` from `django.urls`.
5. `python manage.py check && python manage.py runserver`
6. Visit `http://127.0.0.1:8000/restaurant/`.

The adapted template replaces the original `{% url 'home' %}` with `{% url 'index' %}`, updates static paths to `restaurant/...`, fixes the case of `Grill.jpg`, and uses `{% now "Y" %}` to display the copyright year without extra view context.
