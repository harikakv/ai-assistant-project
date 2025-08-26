from rest_framework import serializers
from .models import InterviewSession, InterviewAnswer, InterviewQuestion

# Serializer for Interview Questions (Read-only)
class InterviewQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = InterviewQuestion
        fields = ["id", "domain", "round", "question_text"]

# Serializer for Interview Answers
class AnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = InterviewAnswer
        fields = ["question_number", "question_text", "user_answer", "created_at"]

# Serializer for Interview Sessions
class SessionSerializer(serializers.ModelSerializer):
    answers = AnswerSerializer(many=True, read_only=True)

    class Meta:
        model = InterviewSession
        fields = [
            "id",
            "domain",
            "round",
            "completed",
            "feedback",
            "created_at",
            "updated_at",
            "answers",
        ]

