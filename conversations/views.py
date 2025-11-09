from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Conversation, Analysis
from .serializers import ConversationCreateSerializer, AnalysisSerializer
from .utils import analyze_conversation
from rest_framework import generics


class ConversationCreateView(generics.CreateAPIView):
    serializer_class = ConversationCreateSerializer
    queryset = Conversation.objects.all()


class TriggerAnalysisView(APIView):
    """POST /api/analyse/ - analyze one conversation"""
    def post(self, request, *args, **kwargs):
        conv_id = request.data.get("conversation_id")
        if not conv_id:
            return Response({"detail": "conversation_id required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            conversation = Conversation.objects.get(id=conv_id)
        except Conversation.DoesNotExist:
            return Response({"detail": "conversation not found"}, status=status.HTTP_404_NOT_FOUND)

        metrics = analyze_conversation(conversation)
        analysis, _ = Analysis.objects.update_or_create(
            conversation=conversation, defaults=metrics
        )

        serializer = AnalysisSerializer(analysis)
        return Response(serializer.data)
    
class ReportsListView(generics.ListAPIView):
    serializer_class = AnalysisSerializer
    def get_queryset(self):
        return Analysis.objects.all().order_by("-created_at")