from django.urls import path
from . import views

urlpatterns = [
    path('', views.main_page),
    path('about', views.biography),
    path('projects/<int:num>', views.portfolio_item),
    path('info', views.system_info),
]
