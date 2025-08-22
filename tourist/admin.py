from django.contrib import admin
from django.utils.html import format_html
from .models import TouristDestination, DestinationImage

class DestinationImageInline(admin.TabularInline):
    model = DestinationImage
    extra = 1
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height: 100px;" />', obj.image.url)
        return ""
    image_preview.short_description = "Preview"

class TouristDestinationAdmin(admin.ModelAdmin):
    inlines = [DestinationImageInline]
    list_display = ['name', 'state', 'district', 'weather']
    search_fields = ['name', 'state', 'district']
    list_filter = ['state', 'district']

admin.site.register(TouristDestination, TouristDestinationAdmin)