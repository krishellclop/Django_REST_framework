from rest_framework import serializers
from .models import InternshipRequest


class InternshipRequestSerializer(serializers.ModelSerializer):
    student_username = serializers.ReadOnlyField(source="student.username")

    class Meta:
        model = InternshipRequest
        fields = [
            "id",
            "student",
            "student_username",
            "company_name",
            "position",
            "start_date",
            "end_date",
            "status",
            "created_at",
        ]
        read_only_fields = ["id", "student", "status", "created_at"]

    # Lab 06 Advanced Challenge C:
    # start_date must be strictly earlier than end_date.
    def validate(self, attrs):
        start_date = attrs.get(
            "start_date",
            getattr(self.instance, "start_date", None),
        )
        end_date = attrs.get(
            "end_date",
            getattr(self.instance, "end_date", None),
        )

        if start_date and end_date and start_date >= end_date:
            raise serializers.ValidationError(
                {"end_date": "End date must be later than start date."}
            )
        return attrs
