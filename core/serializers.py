import base64
from rest_framework import serializers
from .models import SliderImage, Operation, OperationImage, NarrativeCategory, Narrative, HistoryChapter, HistoryTopic, HistoryTopicImage, LeaderNarrative, HeartfeltWriting

class SliderImageSerializer(serializers.ModelSerializer):
    image_base64 = serializers.SerializerMethodField()
    
    class Meta:
        model = SliderImage
        fields = ['id', 'order', 'image_base64']
        
    def get_image_base64(self, obj):
        if obj.image:
            try:
                return base64.b64encode(obj.image.file.read()).decode('utf-8')
            except Exception:
                return None
        return None

class OperationImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = OperationImage
        fields = ['id', 'image']

class OperationSerializer(serializers.ModelSerializer):
    images = OperationImageSerializer(many=True, read_only=True)
    
    class Meta:
        model = Operation
        fields = ['id', 'title', 'description', 'audio', 'images']

class NarrativeSerializer(serializers.ModelSerializer):
    image_base64 = serializers.SerializerMethodField()
    audio_base64 = serializers.SerializerMethodField()
    
    class Meta:
        model = Narrative
        fields = ['id', 'title', 'content', 'image_base64', 'audio_base64', 'created_at']
        
    def get_image_base64(self, obj):
        if obj.image:
            try:
                return base64.b64encode(obj.image.file.read()).decode('utf-8')
            except Exception:
                return None
        return None
        
    def get_audio_base64(self, obj):
        if obj.audio:
            try:                return base64.b64encode(obj.audio.file.read()).decode('utf-8')
            except Exception:
                return None
        return None

class NarrativeCategorySerializer(serializers.ModelSerializer):
    narratives = NarrativeSerializer(many=True, read_only=True)
    
    class Meta:
        model = NarrativeCategory
        fields = ['id', 'name', 'order', 'narratives']

class HistoryTopicImageSerializer(serializers.ModelSerializer):
    image_base64 = serializers.SerializerMethodField()
    
    class Meta:
        model = HistoryTopicImage
        fields = ['id', 'order', 'image_base64']
        
    def get_image_base64(self, obj):
        if obj.image:
            try:
                return base64.b64encode(obj.image.file.read()).decode('utf-8')
            except Exception:
                return None
        return None

class HistoryTopicSerializer(serializers.ModelSerializer):
    images = HistoryTopicImageSerializer(many=True, read_only=True)
    audio_base64 = serializers.SerializerMethodField()
    
    class Meta:
        model = HistoryTopic
        fields = ['id', 'title', 'content', 'images', 'audio_base64']
        
    def get_audio_base64(self, obj):
        if obj.audio:
            try:
                return base64.b64encode(obj.audio.file.read()).decode('utf-8')
            except Exception:
                return None
        return None

class HistoryChapterSerializer(serializers.ModelSerializer):
    topics = HistoryTopicSerializer(many=True, read_only=True)
    
    class Meta:
        model = HistoryChapter
        fields = ['id', 'title', 'order', 'topics']
class LeaderNarrativeSerializer(serializers.ModelSerializer):
    image_base64 = serializers.SerializerMethodField()
    audio_base64 = serializers.SerializerMethodField()
    
    class Meta:
        model = LeaderNarrative
        fields = ['id', 'title', 'content', 'image_base64', 'audio_base64', 'created_at']
        
    def get_image_base64(self, obj):
        if obj.image:
            try:
                return base64.b64encode(obj.image.file.read()).decode('utf-8')
            except Exception:
                return None
        return None
        
    def get_audio_base64(self, obj):
        if obj.audio:
            try:
                return base64.b64encode(obj.audio.file.read()).decode('utf-8')
            except Exception:
                return None
        return None

class HeartfeltWritingSerializer(serializers.ModelSerializer):
    image_base64 = serializers.SerializerMethodField()
    audio_base64 = serializers.SerializerMethodField()
    
    class Meta:
        model = HeartfeltWriting
        fields = ['id', 'writing_type', 'author_name', 'image_base64', 'audio_base64', 'dedicated_to', 'content', 'created_at']
        
    def get_image_base64(self, obj):
        if obj.image:
            try:
                return base64.b64encode(obj.image.file.read()).decode('utf-8')
            except Exception:
                return None
        return None
        
    def get_audio_base64(self, obj):
        if obj.audio:
            try:
                return base64.b64encode(obj.audio.file.read()).decode('utf-8')
            except Exception:
                return None
        return None
