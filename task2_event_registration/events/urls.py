from django.urls import path

from .views import (
    EventDetailView,
    EventListView,
    EventRegisterView,
    MyRegistrationsView,
    SignupView,
)

urlpatterns = [
    path("signup/", SignupView.as_view()),
    path("events/", EventListView.as_view()),
    path("events/<int:pk>/", EventDetailView.as_view()),
    path("events/<int:pk>/register/", EventRegisterView.as_view()),
    path("my-registrations/", MyRegistrationsView.as_view()),
]