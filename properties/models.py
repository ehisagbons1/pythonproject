from django.db import models
from django.contrib.auth.models import User
from agents.models import Agent


class Property(models.Model):
    PROPERTY_TYPES = [
        ('house', 'House'),
        ('apartment', 'Apartment'),
        ('condo', 'Condo'),
        ('townhouse', 'Townhouse'),
        ('land', 'Land'),
        ('commercial', 'Commercial'),
    ]

    STATUS_CHOICES = [
        ('for_sale', 'For Sale'),
        ('for_rent', 'For Rent'),
        ('sold', 'Sold'),
        ('rented', 'Rented'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='for_sale')
    price = models.DecimalField(max_digits=12, decimal_places=2)
    bedrooms = models.PositiveIntegerField()
    bathrooms = models.PositiveIntegerField()
    square_feet = models.PositiveIntegerField()
    lot_size = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    # Location
    address = models.CharField(max_length=300)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=50)
    zip_code = models.CharField(max_length=10)
    
    # Features
    garage = models.PositiveIntegerField(default=0)
    pool = models.BooleanField(default=False)
    garden = models.BooleanField(default=False)
    fireplace = models.BooleanField(default=False)
    air_conditioning = models.BooleanField(default=False)
    
    # Agent and dates
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE, related_name='properties')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Main image
    main_image = models.ImageField(upload_to='properties/', blank=True, null=True)

    def __str__(self):
        return f"{self.title} - {self.city}, {self.state}"

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Properties'


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='properties/images/')
    caption = models.CharField(max_length=200, blank=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.property.title} - Image {self.id}"

    class Meta:
        ordering = ['-is_featured', 'created_at']


class PropertyInquiry(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='inquiries')
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_contacted = models.BooleanField(default=False)

    def __str__(self):
        return f"Inquiry for {self.property.title} from {self.name}"

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Property Inquiries'


class HeroImage(models.Model):
    title = models.CharField(max_length=200, default="Hero Section")
    image = models.ImageField(upload_to='hero/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {'Active' if self.is_active else 'Inactive'}"

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Hero Images'


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=200, default="RealEstate Pro")
    site_logo = models.ImageField(upload_to='site/', blank=True, null=True, help_text="Upload your site logo (recommended size: 200x60px)")
    mobile_number = models.CharField(max_length=20, default="+1 (555) 123-4567")
    email = models.EmailField(default="info@realestatepro.com")
    address = models.TextField(default="123 Main St, City, State 12345")
    facebook_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    instagram_url = models.URLField(blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Site Settings - {self.site_name}"

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"


class AboutPage(models.Model):
    title = models.CharField(max_length=200, default="About Us")
    subtitle = models.CharField(max_length=300, default="Your Trusted Real Estate Partner")
    main_content = models.TextField(default="We are a leading real estate company dedicated to helping you find your dream property.")
    mission = models.TextField(default="Our mission is to provide exceptional real estate services.")
    vision = models.TextField(default="Our vision is to be the most trusted real estate partner.")
    team_image = models.ImageField(upload_to='about/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {'Active' if self.is_active else 'Inactive'}"

    class Meta:
        verbose_name = "About Page"
        verbose_name_plural = "About Page"


class ExperienceCounter(models.Model):
    title = models.CharField(max_length=100)
    count = models.PositiveIntegerField()
    icon = models.CharField(max_length=50, default="fas fa-home")
    description = models.TextField(blank=True, help_text="Brief description of this statistic")
    suffix = models.CharField(max_length=10, blank=True, help_text="Suffix like '+', '%', 'K', etc.")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.count}"

    class Meta:
        ordering = ['order']
        verbose_name = "Experience Counter"
        verbose_name_plural = "Experience Counters"


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100, blank=True)
    company = models.CharField(max_length=100, blank=True)
    content = models.TextField()
    image = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    rating = models.PositiveIntegerField(default=5, choices=[(i, i) for i in range(1, 6)])
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.rating} stars"

    class Meta:
        ordering = ['order']
        verbose_name = "Testimonial"
        verbose_name_plural = "Testimonials"


class Newsletter(models.Model):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    unsubscribed_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.email} - {'Active' if self.is_active else 'Inactive'}"

    class Meta:
        ordering = ['-subscribed_at']
        verbose_name = "Newsletter Subscription"
        verbose_name_plural = "Newsletter Subscriptions"