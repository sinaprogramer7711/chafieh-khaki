from django.db import models

class SliderImage(models.Model):
    image = models.ImageField(upload_to='slider/', verbose_name="Slider Image")
    order = models.IntegerField(default=0, verbose_name="Display Order")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")

    class Meta:
        ordering = ['order']
        verbose_name = "Slider Image"
        verbose_name_plural = "Slider Images"

    def __str__(self):
        return f"Slider Image {self.order}"


class Operation(models.Model):
    title = models.CharField(max_length=200, verbose_name="Operation Title")
    description = models.TextField(verbose_name="Description")
    audio = models.FileField(upload_to='operations_audio/', blank=True, null=True, verbose_name="Audio File")

    class Meta:
        verbose_name = "Operation"
        verbose_name_plural = "Operations"

    def __str__(self):
        return self.title


class OperationImage(models.Model):
    operation = models.ForeignKey(Operation, on_delete=models.CASCADE, related_name='images', verbose_name="Operation")
    image = models.ImageField(upload_to='operations_images/', verbose_name="Image")

    class Meta:
        verbose_name = "Operation Image"
        verbose_name_plural = "Operation Images"

    def __str__(self):
        return f"Image for {self.operation.title}"


class NarrativeCategory(models.Model):
    name = models.CharField(max_length=100, verbose_name="Category Name")
    order = models.IntegerField(default=0, verbose_name="Display Order")

    class Meta:
        ordering = ['order']
        verbose_name = "Narrative Category"
        verbose_name_plural = "Narrative Categories"
    def __str__(self):
        return self.name


class Narrative(models.Model):
    category = models.ForeignKey(NarrativeCategory, on_delete=models.CASCADE, related_name='narratives', verbose_name="Category")
    title = models.CharField(max_length=200, verbose_name="Title")
    content = models.TextField(verbose_name="Content")
    image = models.ImageField(upload_to='narratives/', blank=True, null=True, verbose_name="Image")
    audio = models.FileField(upload_to='narratives_audio/', blank=True, null=True, verbose_name="Audio File")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created At")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Narrative"
        verbose_name_plural = "Narratives"

    def __str__(self):
        return self.title


class HistoryChapter(models.Model):
    title = models.CharField(max_length=200, verbose_name="Chapter Title")
    order = models.IntegerField(default=0, verbose_name="Display Order")

    class Meta:
        ordering = ['order']
        verbose_name = "History Chapter"
        verbose_name_plural = "History Chapters"

    def __str__(self):
        return self.title


class HistoryTopic(models.Model):
    chapter = models.ForeignKey(HistoryChapter, on_delete=models.CASCADE, related_name='topics', verbose_name="Chapter")
    title = models.CharField(max_length=200, verbose_name="Topic Title")
    content = models.TextField(verbose_name="Content")
    audio = models.FileField(upload_to='history_audio/', blank=True, null=True, verbose_name="Audio File")
    order = models.IntegerField(default=0, verbose_name="Display Order")

    class Meta:
        ordering = ['order']
        verbose_name = "History Topic"
        verbose_name_plural = "History Topics"

    def __str__(self):
        return self.title

class HistoryTopicImage(models.Model):
    topic = models.ForeignKey(HistoryTopic, on_delete=models.CASCADE, related_name='images', verbose_name="Topic")
    image = models.ImageField(upload_to='history_images/', verbose_name="Image")
    order = models.IntegerField(default=0, verbose_name="Display Order")

    class Meta:
        ordering = ['order']
        verbose_name = "Topic Image"
        verbose_name_plural = "Topic Images"

    def __str__(self):
        return f"Image for {self.topic.title}"


class LeaderNarrative(models.Model):
    title = models.CharField(max_length=200, verbose_name="Title")
    content = models.TextField(verbose_name="Content")
    image = models.ImageField(upload_to='leader_images/', blank=True, null=True, verbose_name="Image")
    audio = models.FileField(upload_to='leader_audio/', blank=True, null=True, verbose_name="Audio File")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created At")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Leader Narrative"
        verbose_name_plural = "Leader Narratives"

    def __str__(self):
        return self.title


class HeartfeltWriting(models.Model):
    WRITING_TYPE_CHOICES = [
        ('narrative', 'Narrative'),
        ('personal', 'Personal'),
    ]
    
    device_id = models.CharField(max_length=100, verbose_name="Device ID")
    writing_type = models.CharField(max_length=20, choices=WRITING_TYPE_CHOICES, verbose_name="Writing Type")
    author_name = models.CharField(max_length=100, verbose_name="Author Name")
    image = models.ImageField(upload_to='writings_images/', blank=True, null=True, verbose_name="Image")
    audio = models.FileField(upload_to='writings_audio/', blank=True, null=True, verbose_name="Audio File")
    dedicated_to = models.CharField(max_length=200, blank=True, null=True, verbose_name="Dedicated To")
    content = models.TextField(verbose_name="Content")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created At")

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Heartfelt Writing"
        verbose_name_plural = "Heartfelt Writings"
    def __str__(self):
        return f"Writing by {self.author_name}"