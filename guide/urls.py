from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("assessment/", views.assessment, name="assessment"),
    path("result/<int:pk>/", views.result, name="result"),
    path("roadmap/", views.roadmap, name="roadmap"),
    path("careers/", views.careers, name="careers"),
    path("chat/", views.chat, name="chat"),
]
