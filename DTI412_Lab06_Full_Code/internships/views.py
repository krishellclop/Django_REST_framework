from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import InternshipRequest
from .serializers import InternshipRequestSerializer


class InternshipRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Each student sees their own requests.
        queryset = InternshipRequest.objects.filter(student=self.request.user)

        # Lab 06 Advanced Challenge B: filter by status query parameter.
        status_value = self.request.query_params.get("status")
        if status_value:
            queryset = queryset.filter(status=status_value.upper())

        return queryset

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = InternshipRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return InternshipRequest.objects.filter(student=self.request.user)
