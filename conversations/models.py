from django.db import models
from django.utils import timezone

class Conversation(models.Model):
    title = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Conversation {self.id}: {self.title or ''}"

class Message(models.Model):
    conversation = models.ForeignKey(Conversation, related_name="messages", on_delete=models.CASCADE)
    sender = models.CharField(max_length=20)  # 'user' or 'ai'
    message = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.sender}: {self.message[:50]}"

class Analysis(models.Model):
    conversation = models.OneToOneField(Conversation, related_name="analysis", on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)

    clarity = models.FloatField()
    relevance = models.FloatField()
    accuracy = models.FloatField()
    completeness = models.FloatField()
    empathy = models.FloatField()
    sentiment = models.FloatField()
    fallback_count = models.IntegerField()
    resolution = models.BooleanField()
    escalation_needed = models.BooleanField()
    response_time = models.FloatField(null=True, blank=True)
    overall_score = models.FloatField()

    def __str__(self):
        return f"Analysis for {self.conversation_id} - score {self.overall_score:.2f}"
