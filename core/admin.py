from django.contrib import admin
from .models import (
    SliderImage, Operation, OperationImage, NarrativeCategory, Narrative, 
    HistoryChapter, HistoryTopic, HistoryTopicImage, LeaderNarrative, HeartfeltWriting
)

@admin.register(SliderImage)
class SliderImageAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'is_active', 'image')
    list_editable = ('order', 'is_active')

class OperationImageInline(admin.TabularInline):
    model = OperationImage
    extra = 1

@admin.register(Operation)
class OperationAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    inlines = [OperationImageInline]

@admin.register(NarrativeCategory)
class NarrativeCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'order')
    list_editable = ('order',)

@admin.register(Narrative)
class NarrativeAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'created_at')
    list_filter = ('category',)

@admin.register(HistoryChapter)
class HistoryChapterAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'order')
    list_editable = ('order',)

class HistoryTopicImageInline(admin.TabularInline):
    model = HistoryTopicImage
    extra = 1

@admin.register(HistoryTopic)
class HistoryTopicAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'chapter', 'order')
    list_filter = ('chapter',)
    inlines = [HistoryTopicImageInline]

@admin.register(LeaderNarrative)
class LeaderNarrativeAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'created_at')

@admin.register(HeartfeltWriting)
class HeartfeltWritingAdmin(admin.ModelAdmin):
    list_display = ('id', 'author_name', 'writing_type', 'device_id', 'created_at')
    list_filter = ('writing_type',)
    search_fields = ('author_name', 'dedicated_to', 'content')