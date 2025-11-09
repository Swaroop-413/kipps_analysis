from rest_framework import serializers
from .models import Conversation, Message, Analysis


class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        fields = ["id", "sender", "message", "created_at"]


class ConversationCreateSerializer(serializers.ModelSerializer):
    messages = MessageSerializer(many=True)

    class Meta:
        model = Conversation
        fields = ["id", "title", "messages"]

    def create(self, validated_data):
        messages_data = validated_data.pop("messages", [])
        conversation = Conversation.objects.create(**validated_data)
        for m in messages_data:
            Message.objects.create(conversation=conversation, **m)
        return conversation


class AnalysisSerializer(serializers.ModelSerializer):
    conversation_id = serializers.IntegerField(
        source="conversation.id", read_only=True)

    class Meta:
        model = Analysis
        fields = [
            "id", "conversation_id", "created_at", "clarity", "relevance", "accuracy", "completeness",
            "empathy", "sentiment", "fallback_count", "resolution", "escalation_needed", "response_time", "overall_score",
        ]
