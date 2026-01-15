from django.contrib import admin
from .models import ScamCategory, ScamReport, Story

@admin.register(ScamCategory)
class ScamCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')

@admin.register(ScamReport)
class ScamReportAdmin(admin.ModelAdmin):
    list_display = ('platform', 'category', 'created_at')

@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ('scam_type', 'amount_lost')