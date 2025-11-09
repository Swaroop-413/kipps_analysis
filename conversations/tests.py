from django.test import TestCase
from rest_framework.test import APIClient
from .models import Conversation, Message

class AnalysisTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_resolved_conversation_has_high_score(self):
        # create conversation
        conv = Conversation.objects.create(title="Resolved order")
        Message.objects.create(conversation=conv, sender="user", message="My order 12345 is delayed")
        Message.objects.create(conversation=conv, sender="ai", message="Your order 12345 has been shipped successfully.")
        
        # trigger analysis
        response = self.client.post("/api/analyse/", {"conversation_id": conv.id}, format="json")
        data = response.json()

        self.assertEqual(response.status_code, 200)
        self.assertTrue(data["resolution"])
        self.assertFalse(data["escalation_needed"])
        self.assertGreater(data["overall_score"], 0.6)

    def test_unresolved_negative_conversation_escalates(self):
        conv = Conversation.objects.create(title="Upset user")
        Message.objects.create(conversation=conv, sender="user", message="This service is terrible!")
        Message.objects.create(conversation=conv, sender="ai", message="I don't know what happened.")
        
        response = self.client.post("/api/analyse/", {"conversation_id": conv.id}, format="json")
        data = response.json()

        self.assertTrue(data["escalation_needed"])
        self.assertGreaterEqual(data["fallback_count"], 1)
