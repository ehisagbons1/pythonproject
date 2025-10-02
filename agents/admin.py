from django.contrib import admin
from .models import Agent


@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ['user', 'license_number', 'phone', 'experience_years', 'created_at']
    list_filter = ['experience_years', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'user__email', 'license_number', 'phone']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('user', 'phone', 'bio', 'profile_picture')
        }),
        ('Professional Information', {
            'fields': ('license_number', 'experience_years')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )