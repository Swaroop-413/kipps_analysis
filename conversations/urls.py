from django.urls import path
from .views import ConversationCreateView
from .views import TriggerAnalysisView
from .views import ReportsListView

urlpatterns = [
    path("conversations/", ConversationCreateView.as_view(),
         name="create-conversation"),
    path("analyse/", TriggerAnalysisView.as_view(), name="trigger-analysis"),
]

urlpatterns = [
    path("conversations/", ConversationCreateView.as_view(),
         name="create-conversation"),
    path("analyse/", TriggerAnalysisView.as_view(), name="trigger-analysis"),
    path("reports/", ReportsListView.as_view(), name="reports-list"),
]
