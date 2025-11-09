from django.contrib import admin
from django.http import HttpResponse
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView


def home(request):
    return HttpResponse("<h2>Welcome! Go to <a href='/api/docs/'>API Docs</a></h2>")


urlpatterns = [
    path("", home),
    path("admin/", admin.site.urls),
    path("api/", include("conversations.urls")),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"),
         name="swagger-ui"),
]
