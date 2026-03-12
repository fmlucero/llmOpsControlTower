from rest_framework import serializers
from .models import ModelConfig, LLMRequest, EvaluationScore

class ModelConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = ModelConfig
        fields = '__all__'

class EvaluationScoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = EvaluationScore
        fields = '__all__'

class LLMRequestSerializer(serializers.ModelSerializer):
    evaluation = EvaluationScoreSerializer(read_only=True)
    
    class Meta:
        model = LLMRequest
        fields = '__all__'
