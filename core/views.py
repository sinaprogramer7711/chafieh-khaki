from rest_framework import generics
from rest_framework.response import Response
from .models import (
    SliderImage, Operation, NarrativeCategory, HistoryChapter, 
    LeaderNarrative, HeartfeltWriting
)
from .serializers import (
    SliderImageSerializer, OperationSerializer, NarrativeCategorySerializer, 
    HistoryChapterSerializer, LeaderNarrativeSerializer, HeartfeltWritingSerializer
)

class SliderListAPIView(generics.ListAPIView):
    queryset = SliderImage.objects.filter(is_active=True).order_by('order')
    serializer_class = SliderImageSerializer

class OperationListAPIView(generics.ListAPIView):
    queryset = Operation.objects.all()
    serializer_class = OperationSerializer

class NarrativeCategoryListAPIView(generics.ListAPIView):
    queryset = NarrativeCategory.objects.all().order_by('order')
    serializer_class = NarrativeCategorySerializer

class HistoryChapterListAPIView(generics.ListAPIView):
    queryset = HistoryChapter.objects.all().order_by('order')
    serializer_class = HistoryChapterSerializer

class LeaderNarrativeListAPIView(generics.ListAPIView):
    queryset = LeaderNarrative.objects.all().order_by('-created_at')
    serializer_class = LeaderNarrativeSerializer

class HeartfeltWritingListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = HeartfeltWritingSerializer

    def get_queryset(self):
        device_id = self.request.query_params.get('device_id', '')
        if device_id:
            return HeartfeltWriting.objects.filter(device_id=device_id).order_by('-created_at')
        return HeartfeltWriting.objects.none()

    def perform_create(self, serializer):
        device_id = self.request.data.get('device_id', 'unknown')
        serializer.save(device_id=device_id)