from django.urls import path, include
from django.conf import settings
from django.views.generic import RedirectView
from django.conf.urls.static import static
from django.urls import re_path
from django.views.generic import TemplateView

urlpatterns = [
    path('api/', include('api.urls')),
    path('frontend/', TemplateView.as_view(template_name="index.html")),
    path('', RedirectView.as_view(url='/frontend/')),
]
