from django.urls import path
from . views import *

urlpatterns = [
    path('', home, name='home'),
    path('categories/', categories, name='categories'),
    path('report/', report_scam, name='report'),
    path('stories/', stories, name='stories'),
    path('checker/', checker, name='checker'),
    path("scan/", external_scan, name="external_scan"),
]
