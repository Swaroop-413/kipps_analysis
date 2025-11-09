from django.contrib import admin
from .models import Conversation, Message, Analysis

class MessageInline(admin.TabularInline):
    model = Message
    extra = 0

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "created_at")
    inlines = [MessageInline]

@admin.register(Analysis)
class AnalysisAdmin(admin.ModelAdmin):
    list_display = ("id", "conversation", "overall_score", "created_at", "escalation_needed")
    readonly_fields = ("created_at",)
