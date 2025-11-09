from rest_framework import generics
from .models import Conversation
from .serializers import ConversationCreateSerializer

class ConversationCreateView(generics.CreateAPIView):
    serializer_class = ConversationCreateSerializer
    queryset = Conversation.objects.all()
