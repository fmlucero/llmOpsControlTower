from django.contrib import admin
from .models import ModelConfig, LLMRequest, EvaluationScore

@admin.register(ModelConfig)
class ModelConfigAdmin(admin.ModelAdmin):
    list_display = ('name', 'provider', 'temperature', 'is_active')
    list_filter = ('provider', 'is_active')
    search_fields = ('name',)

@admin.register(LLMRequest)
class LLMRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'model_name_used', 'latency_ms', 'estimated_cost', 'created_at')
    list_filter = ('model_name_used', 'created_at')
    search_fields = ('prompt', 'response')

@admin.register(EvaluationScore)
class EvaluationScoreAdmin(admin.ModelAdmin):
    list_display = ('llm_request', 'score', 'created_at')
    list_filter = ('score', 'created_at')
