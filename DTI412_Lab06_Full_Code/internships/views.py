
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import InternshipRequest
from .serializers import InternshipRequestSerializer


# Challenge B: Query Parameter Filtering
class InternshipRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = InternshipRequest.objects.filter(
            student=self.request.user
        )

        # Filter by internship status
        status_value = self.request.query_params.get("status")

        if status_value:
            queryset = queryset.filter(
                status=status_value.upper()
            )

        return queryset

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


# Retrieve, Update and Delete
class InternshipRequestDetailView(
    generics.RetrieveUpdateDestroyAPIView
):
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return InternshipRequest.objects.filter(
            student=self.request.user
        )
