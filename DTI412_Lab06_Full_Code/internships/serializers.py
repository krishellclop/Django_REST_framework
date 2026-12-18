
from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import InternshipRequest

User = get_user_model()


# Challenge A: Nested Student Serializer
class StudentSerializer(serializers.ModelSerializer):
    role = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = ["username", "email", "role"]

    def get_role(self, obj):
        # Use the user's actual role if available.
        # Django's default User model has no role field.
        return getattr(obj, "role", "Student")


class InternshipRequestSerializer(serializers.ModelSerializer):
    student = StudentSerializer(read_only=True)

    class Meta:
        model = InternshipRequest
        fields = [
            "id",
            "student",
            "company_name",
            "position",
            "start_date",
            "end_date",
            "status",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "student",
            "status",
            "created_at",
        ]

    # Challenge C: Serializer Field Validation
    def validate(self, attrs):
        start_date = attrs.get(
            "start_date",
            getattr(self.instance, "start_date", None)
        )

        end_date = attrs.get(
            "end_date",
            getattr(self.instance, "end_date", None)
        )

        if start_date and end_date and start_date >= end_date:
            raise serializers.ValidationError({
                "end_date": "End date must be later than start date."
            })

        return attrs
