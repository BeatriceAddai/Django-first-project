from django.urls import path
from .views import HomePageView, AboutPageView

#URL CONF
urlpatterns = [
    path("", HomePageView.as_view(), name='home'),
    path("about/", AboutPageView.as_view(), name='about'),
]


    
