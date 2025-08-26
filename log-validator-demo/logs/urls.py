from django.urls import path
from .views import AnalyzeLogs
urlpatterns=[path('analyze/', AnalyzeLogs.as_view())]
