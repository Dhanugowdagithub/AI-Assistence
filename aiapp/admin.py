from django.contrib import admin
from .models import login
from .models import registration
from .models import MeditationMode

# Register your models here.
admin.site.register(login),
admin.site.register(registration),

admin.site.register(MeditationMode)
class MeditationModeAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'mode_key',
        'duration_minutes',
        'is_active'
    )
    list_filter = ('is_active',)
    search_fields = ('title', 'mode_key')
