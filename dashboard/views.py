from django.shortcuts import render
from django.db.models import Avg, Sum
from monitor.models import LLMRequest, ModelConfig, EvaluationScore

def overview(request):
    """Main dashboard overview with KPIs"""
    total_requests = LLMRequest.objects.count()
    avg_latency = LLMRequest.objects.aggregate(Avg('latency_ms'))['latency_ms__avg'] or 0
    total_cost = LLMRequest.objects.aggregate(Sum('estimated_cost'))['estimated_cost__sum'] or 0
    avg_score = EvaluationScore.objects.aggregate(Avg('score'))['score__avg'] or 0

    recent_requests = LLMRequest.objects.order_by('-created_at')[:5]

    context = {
        'total_requests': total_requests,
        'avg_latency': round(avg_latency, 2),
        'total_cost': round(total_cost, 4),
        'avg_score': round(avg_score, 2),
        'recent_requests': recent_requests
    }
    return render(request, 'dashboard/overview.html', context)

def requests_explorer(request):
    """View to explore all LLM requests"""
    requests_list = LLMRequest.objects.all().order_by('-created_at')
    
    context = {
        'requests_list': requests_list
    }
    return render(request, 'dashboard/requests_explorer.html', context)

def models_manager(request):
    """View to manage model configs"""
    configs = ModelConfig.objects.all()
    
    context = {
        'configs': configs
    }
    return render(request, 'dashboard/models_manager.html', context)
