from django.contrib.auth.models import User
from rest_framework import serializers

from .models import Application, Job


class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)


class JobSerializer(serializers.ModelSerializer):
    posted_by = serializers.ReadOnlyField(source="posted_by.username")

    class Meta:
        model = Job
        fields = [
            "id",
            "title",
            "company",
            "description",
            "location",
            "salary",
            "posted_by",
            "created_at",
        ]


class ApplicationSerializer(serializers.ModelSerializer):
    job = JobSerializer(read_only=True)

    class Meta:
        model = Application
        fields = ["id", "job", "cover_letter", "applied_at"]


class ReceivedApplicationSerializer(serializers.ModelSerializer):
    applicant = serializers.ReadOnlyField(source="user.username")
    job_title = serializers.ReadOnlyField(source="job.title")

    class Meta:
        model = Application
        fields = ["id", "applicant", "job_title", "cover_letter", "applied_at"]