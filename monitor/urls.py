from django.urls import path
from .api import LLMRequestListCreateView, EvaluationScoreCreateView, dashboard_stats

app_name = 'monitor'

urlpatterns = [
    path('api/log/', LLMRequestListCreateView.as_view(), name='api-log'),
    path('api/requests/', LLMRequestListCreateView.as_view(), name='api-requests-list'),
    path('api/evaluate/', EvaluationScoreCreateView.as_view(), name='api-evaluate'),
    path('api/stats/', dashboard_stats, name='api-stats'),
]
