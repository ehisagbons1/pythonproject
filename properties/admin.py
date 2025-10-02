from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Property, PropertyImage, PropertyInquiry, HeroImage, SiteSettings, AboutPage, ExperienceCounter, Testimonial, Newsletter


class PropertyImageInline(admin.TabularInline):
    model = PropertyImage
    extra = 1
    fields = ['image', 'caption', 'is_featured']


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ['title', 'property_type', 'status', 'price', 'city', 'state', 'agent', 'created_at']
    list_filter = ['property_type', 'status', 'city', 'state', 'created_at']
    search_fields = ['title', 'description', 'address', 'city', 'state', 'zip_code']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [PropertyImageInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'property_type', 'status', 'price')
        }),
        ('Property Details', {
            'fields': ('bedrooms', 'bathrooms', 'square_feet', 'lot_size', 'main_image')
        }),
        ('Location', {
            'fields': ('address', 'city', 'state', 'zip_code')
        }),
        ('Features', {
            'fields': ('garage', 'pool', 'garden', 'fireplace', 'air_conditioning'),
            'classes': ('collapse',)
        }),
        ('Agent & Dates', {
            'fields': ('agent', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    list_display = ['property', 'caption', 'is_featured', 'created_at']
    list_filter = ['is_featured', 'created_at']
    search_fields = ['property__title', 'caption']


@admin.register(PropertyInquiry)
class PropertyInquiryAdmin(admin.ModelAdmin):
    list_display = ['property', 'name', 'email', 'phone', 'is_contacted', 'created_at']
    list_filter = ['is_contacted', 'created_at']
    search_fields = ['name', 'email', 'property__title']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Inquiry Details', {
            'fields': ('property', 'name', 'email', 'phone', 'message')
        }),
        ('Status', {
            'fields': ('is_contacted', 'created_at')
        }),
    )


@admin.register(HeroImage)
class HeroImageAdmin(admin.ModelAdmin):
    list_display = ['image_preview', 'title', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title']
    readonly_fields = ['created_at', 'updated_at', 'image_preview']
    list_per_page = 10
    actions = ['activate_selected', 'deactivate_selected']
    
    fieldsets = (
        ('Hero Image Details', {
            'fields': ('title', 'image', 'image_preview', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def image_preview(self, obj):
        """Display image preview in admin list"""
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="width: 100px; height: 60px; object-fit: cover; border-radius: 5px;" />')
        return "No Image"
    image_preview.short_description = "Preview"
    
    def get_queryset(self, request):
        """Optimize queryset for admin list"""
        return super().get_queryset(request).order_by('-created_at')
    
    def save_model(self, request, obj, form, change):
        """Ensure only one active hero image at a time"""
        if obj.is_active:
            # Deactivate all other hero images
            HeroImage.objects.filter(is_active=True).exclude(pk=obj.pk).update(is_active=False)
        super().save_model(request, obj, form, change)
    
    def activate_selected(self, request, queryset):
        """Activate selected hero images (only one will be active)"""
        # First deactivate all
        HeroImage.objects.filter(is_active=True).update(is_active=False)
        # Then activate the first selected one
        if queryset.exists():
            first_obj = queryset.first()
            first_obj.is_active = True
            first_obj.save()
            self.message_user(request, f"Activated '{first_obj.title}' as the active hero image.")
        else:
            self.message_user(request, "No hero images selected.")
    activate_selected.short_description = "Activate selected hero image"
    
    def deactivate_selected(self, request, queryset):
        """Deactivate selected hero images"""
        updated = queryset.update(is_active=False)
        self.message_user(request, f"Deactivated {updated} hero image(s).")
    deactivate_selected.short_description = "Deactivate selected hero images"


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'logo_preview', 'mobile_number', 'email', 'updated_at']
    readonly_fields = ['created_at', 'updated_at', 'logo_preview']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('site_name', 'site_logo', 'logo_preview')
        }),
        ('Contact Information', {
            'fields': ('mobile_number', 'email', 'address')
        }),
        ('Social Media Links', {
            'fields': ('facebook_url', 'twitter_url', 'instagram_url', 'linkedin_url'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def logo_preview(self, obj):
        """Display logo preview in admin"""
        if obj.site_logo:
            return mark_safe(f'<img src="{obj.site_logo.url}" style="max-height: 100px; max-width: 200px; object-fit: contain;" />')
        return "No Logo Uploaded"
    logo_preview.short_description = "Logo Preview"
    
    def has_add_permission(self, request):
        # Only allow one site settings instance
        return not SiteSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Prevent deletion of site settings
        return False


@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    list_display = ['title', 'subtitle', 'is_active', 'updated_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'subtitle']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Page Information', {
            'fields': ('title', 'subtitle', 'is_active')
        }),
        ('Content', {
            'fields': ('main_content', 'mission', 'vision', 'team_image')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def has_add_permission(self, request):
        # Only allow one about page instance
        return not AboutPage.objects.exists()


@admin.register(ExperienceCounter)
class ExperienceCounterAdmin(admin.ModelAdmin):
    list_display = ['title', 'count', 'suffix', 'icon', 'is_active', 'order']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'description']
    list_editable = ['count', 'suffix', 'is_active', 'order']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Counter Information', {
            'fields': ('title', 'count', 'suffix', 'icon', 'description', 'is_active', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'rating', 'is_active', 'order']
    list_filter = ['is_active', 'rating', 'created_at']
    search_fields = ['name', 'position', 'company']
    list_editable = ['is_active', 'order']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'position', 'company', 'image')
        }),
        ('Testimonial Content', {
            'fields': ('content', 'rating')
        }),
        ('Display Settings', {
            'fields': ('is_active', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ['email', 'name', 'is_active', 'subscribed_at']
    list_filter = ['is_active', 'subscribed_at']
    search_fields = ['email', 'name']
    list_editable = ['is_active']
    readonly_fields = ['subscribed_at', 'unsubscribed_at']
    
    fieldsets = (
        ('Subscription Information', {
            'fields': ('email', 'name', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('subscribed_at', 'unsubscribed_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['activate_subscriptions', 'deactivate_subscriptions']
    
    def activate_subscriptions(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f"Activated {updated} newsletter subscription(s).")
    activate_subscriptions.short_description = "Activate selected subscriptions"
    
    def deactivate_subscriptions(self, request, queryset):
        from django.utils import timezone
        updated = queryset.update(is_active=False, unsubscribed_at=timezone.now())
        self.message_user(request, f"Deactivated {updated} newsletter subscription(s).")
    deactivate_subscriptions.short_description = "Deactivate selected subscriptions"