from django.db import models

class ModelConfig(models.Model):
    name = models.CharField(max_length=100, unique=True)
    provider = models.CharField(max_length=100, default='huggingface')
    temperature = models.FloatField(default=0.7)
    max_tokens = models.IntegerField(default=1024)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.provider})"

class LLMRequest(models.Model):
    model_config = models.ForeignKey(ModelConfig, on_delete=models.SET_NULL, null=True, blank=True)
    model_name_used = models.CharField(max_length=100) # Fallback if config is deleted
    prompt = models.TextField()
    response = models.TextField()
    latency_ms = models.IntegerField(help_text="Response time in milliseconds")
    tokens_used = models.IntegerField(help_text="Total tokens (prompt + completion)")
    estimated_cost = models.FloatField(default=0.0, help_text="Estimated cost in USD")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request to {self.model_name_used} at {self.created_at.strftime('%Y-%m-%d %H:%M:%S')}"

class EvaluationScore(models.Model):
    llm_request = models.OneToOneField(LLMRequest, on_delete=models.CASCADE, related_name='evaluation')
    score = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)], help_text="Score from 1 to 5")
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Score {self.score} for Request {self.llm_request.id}"
