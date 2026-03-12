from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.db.models import Avg, Sum, Count
from .models import ModelConfig, LLMRequest, EvaluationScore
from .serializers import ModelConfigSerializer, LLMRequestSerializer, EvaluationScoreSerializer

class LLMRequestListCreateView(generics.ListCreateAPIView):
    """
    GET: List all requests, optionally filter by model.
    POST: Log a new LLM interaction.
    """
    queryset = LLMRequest.objects.all().order_by('-created_at')
    serializer_class = LLMRequestSerializer

    def get_queryset(self):
        qs = super().get_queryset()
        model_name = self.request.query_params.get('model_name')
        if model_name:
            qs = qs.filter(model_name_used=model_name)
        return qs

class EvaluationScoreCreateView(generics.CreateAPIView):
    """
    POST: Create an evaluation score for a specific LLM request.
    """
    queryset = EvaluationScore.objects.all()
    serializer_class = EvaluationScoreSerializer

@api_view(['GET'])
def dashboard_stats(request):
    """Aggregated stats for the dashboard overview"""
    total_requests = LLMRequest.objects.count()
    avg_latency = LLMRequest.objects.aggregate(Avg('latency_ms'))['latency_ms__avg'] or 0
    total_cost = LLMRequest.objects.aggregate(Sum('estimated_cost'))['estimated_cost__sum'] or 0
    avg_score = EvaluationScore.objects.aggregate(Avg('score'))['score__avg'] or 0

    return Response({
        "total_requests": total_requests,
        "avg_latency_ms": round(avg_latency, 2),
        "total_cost_usd": round(total_cost, 4),
        "avg_quality_score": round(avg_score, 2)
    })
