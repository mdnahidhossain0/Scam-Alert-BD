from django.conf import settings
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('nahid/', admin.site.urls),
    path('', include('app.urls')),
]

if settings.DEBUG:
    urlpatterns += [
        path("__reload__/", include("django_browser_reload.urls")),
    ]