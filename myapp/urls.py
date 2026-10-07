from django.urls import path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.index),
    path('hello/', views.hello),
    path('greet/<name>/', views.greet),
    path('about/', views.about),
    path('search/', views.search),
path(
    "visitors/<int:visitor_id>/",
    views.visitor_detail,
    name="visitor_detail",
),

] +static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
