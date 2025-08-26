from django.db import models

# Create your models here.

from django.db import models

class InterviewQuestion(models.Model):
    domain = models.CharField(max_length=100)
    question = models.TextField()
    answer = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.domain} - {self.question[:50]}"


import uuid
from django.db import models

class InterviewSession(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    domain = models.CharField(max_length=50)
    round = models.PositiveSmallIntegerField(default=1)
    completed = models.BooleanField(default=False)
    feedback = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        status = "done" if self.completed else f"round {self.round}"
        return f"{self.id} • {self.domain} • {status}"

class InterviewAnswer(models.Model):
    session = models.ForeignKey(InterviewSession, on_delete=models.CASCADE, related_name="answers")
    question_number = models.PositiveSmallIntegerField()
    question_text = models.TextField()
    user_answer = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("session", "question_number")
        ordering = ["question_number"]

    def __str__(self):
        return f"{self.session_id} • Q{self.question_number}"
