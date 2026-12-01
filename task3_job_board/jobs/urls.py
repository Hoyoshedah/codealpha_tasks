from django.urls import path

from .views import (
    ApplyView,
    JobDetailView,
    JobListCreateView,
    MyApplicationsView,
    ReceivedApplicationsView,
    SignupView,
)

urlpatterns = [
    path("signup/", SignupView.as_view()),
    path("jobs/", JobListCreateView.as_view()),
    path("jobs/<int:pk>/", JobDetailView.as_view()),
    path("jobs/<int:pk>/apply/", ApplyView.as_view()),
    path("my-applications/", MyApplicationsView.as_view()),
    path("received-applications/", ReceivedApplicationsView.as_view()),
]