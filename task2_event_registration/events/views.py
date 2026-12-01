from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Event, Registration
from .serializers import (
    EventSerializer,
    RegistrationSerializer,
    SignupSerializer,
)


class SignupView(generics.CreateAPIView):
    serializer_class = SignupSerializer
    permission_classes = [permissions.AllowAny]


class EventListView(generics.ListAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.AllowAny]


class EventDetailView(generics.RetrieveAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [permissions.AllowAny]


class EventRegisterView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        event = get_object_or_404(Event, pk=pk)

        if Registration.objects.filter(user=request.user, event=event).exists():
            return Response(
                {"detail": "You are already registered for this event."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if event.spots_left <= 0:
            return Response(
                {"detail": "This event is full."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        registration = Registration.objects.create(user=request.user, event=event)
        data = RegistrationSerializer(registration).data
        return Response(data, status=status.HTTP_201_CREATED)

    def delete(self, request, pk):
        registration = get_object_or_404(
            Registration, user=request.user, event_id=pk
        )
        registration.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class MyRegistrationsView(generics.ListAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Registration.objects.filter(user=self.request.user)