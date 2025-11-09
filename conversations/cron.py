from .models import Conversation, Analysis
from .utils import analyze_conversation

def run_daily_analysis():
    """Run daily to analyze conversations without analysis."""
    unanalyzed = Conversation.objects.filter(analysis__isnull=True)
    for c in unanalyzed:
        metrics = analyze_conversation(c)
        Analysis.objects.create(conversation=c, **metrics)
