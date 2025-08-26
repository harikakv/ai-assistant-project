from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import InterviewSession, InterviewAnswer

class AnswerInline(admin.TabularInline):
    model = InterviewAnswer
    extra = 0
    readonly_fields = ("question_number", "question_text", "user_answer", "created_at")

@admin.register(InterviewSession)
class InterviewSessionAdmin(admin.ModelAdmin):
    list_display = ("id", "domain", "round", "completed", "created_at")
    list_filter = ("domain", "completed")
    inlines = [AnswerInline]
