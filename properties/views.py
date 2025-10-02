from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib import messages
from django.http import JsonResponse
from .models import Property, PropertyInquiry, HeroImage, SiteSettings, AboutPage, ExperienceCounter, Testimonial, Newsletter
from agents.models import Agent


def home(request):
    """Home page with featured properties"""
    featured_properties = Property.objects.filter(status__in=['for_sale', 'for_rent'])[:6]
    agents = Agent.objects.all()[:4]
    hero_image = HeroImage.objects.filter(is_active=True).first()
    experience_counters = ExperienceCounter.objects.filter(is_active=True).order_by('order')
    testimonials = Testimonial.objects.filter(is_active=True).order_by('order')[:6]
    
    context = {
        'featured_properties': featured_properties,
        'agents': agents,
        'hero_image': hero_image,
        'experience_counters': experience_counters,
        'testimonials': testimonials,
    }
    return render(request, 'properties/home.html', context)


def property_list(request):
    """List all properties with filtering and pagination"""
    properties = Property.objects.filter(status__in=['for_sale', 'for_rent'])
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        properties = properties.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(city__icontains=search_query) |
            Q(state__icontains=search_query) |
            Q(address__icontains=search_query)
        )
    
    # Filter by property type
    property_type = request.GET.get('property_type')
    if property_type:
        properties = properties.filter(property_type=property_type)
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        properties = properties.filter(status=status)
    
    # Filter by price range
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    if min_price:
        properties = properties.filter(price__gte=min_price)
    if max_price:
        properties = properties.filter(price__lte=max_price)
    
    # Filter by bedrooms
    bedrooms = request.GET.get('bedrooms')
    if bedrooms:
        properties = properties.filter(bedrooms__gte=bedrooms)
    
    # Pagination
    paginator = Paginator(properties, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'property_type': property_type,
        'status': status,
        'min_price': min_price,
        'max_price': max_price,
        'bedrooms': bedrooms,
        'property_types': Property.PROPERTY_TYPES,
        'status_choices': Property.STATUS_CHOICES,
    }
    return render(request, 'properties/property_list.html', context)


def property_detail(request, pk):
    """Property detail view"""
    property = get_object_or_404(Property, pk=pk)
    related_properties = Property.objects.filter(
        city=property.city,
        status__in=['for_sale', 'for_rent']
    ).exclude(pk=pk)[:4]
    
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')
        
        if name and email and message:
            PropertyInquiry.objects.create(
                property=property,
                name=name,
                email=email,
                phone=phone,
                message=message
            )
            messages.success(request, 'Your inquiry has been sent successfully!')
            return redirect('property_detail', pk=pk)
        else:
            messages.error(request, 'Please fill in all required fields.')
    
    context = {
        'property': property,
        'related_properties': related_properties,
    }
    return render(request, 'properties/property_detail.html', context)


def agent_list(request):
    """List all agents"""
    agents = Agent.objects.all()
    
    context = {
        'agents': agents,
    }
    return render(request, 'properties/agent_list.html', context)


def agent_detail(request, pk):
    """Agent detail view"""
    agent = get_object_or_404(Agent, pk=pk)
    properties = Property.objects.filter(agent=agent, status__in=['for_sale', 'for_rent'])
    
    context = {
        'agent': agent,
        'properties': properties,
    }
    return render(request, 'properties/agent_detail.html', context)


def about(request):
    """About page view"""
    about_page = AboutPage.objects.filter(is_active=True).first()
    experience_counters = ExperienceCounter.objects.filter(is_active=True).order_by('order')
    testimonials = Testimonial.objects.filter(is_active=True).order_by('order')
    agents = Agent.objects.all()[:6]
    
    context = {
        'about_page': about_page,
        'experience_counters': experience_counters,
        'testimonials': testimonials,
        'agents': agents,
    }
    return render(request, 'properties/about.html', context)


def newsletter_subscribe(request):
    """Newsletter subscription view"""
    if request.method == 'POST':
        email = request.POST.get('email')
        name = request.POST.get('name', '')
        
        if email:
            try:
                newsletter, created = Newsletter.objects.get_or_create(
                    email=email,
                    defaults={'name': name, 'is_active': True}
                )
                
                if created:
                    messages.success(request, 'Thank you for subscribing to our newsletter!')
                else:
                    if not newsletter.is_active:
                        newsletter.is_active = True
                        newsletter.name = name
                        newsletter.save()
                        messages.success(request, 'Welcome back! You have been resubscribed.')
                    else:
                        messages.info(request, 'You are already subscribed to our newsletter.')
                        
            except Exception as e:
                messages.error(request, 'An error occurred. Please try again.')
        else:
            messages.error(request, 'Please enter a valid email address.')
    
    return redirect(request.META.get('HTTP_REFERER', '/'))


def newsletter_unsubscribe(request):
    """Newsletter unsubscribe view"""
    if request.method == 'POST':
        email = request.POST.get('email')
        
        if email:
            try:
                newsletter = Newsletter.objects.get(email=email)
                newsletter.is_active = False
                from django.utils import timezone
                newsletter.unsubscribed_at = timezone.now()
                newsletter.save()
                messages.success(request, 'You have been unsubscribed from our newsletter.')
            except Newsletter.DoesNotExist:
                messages.error(request, 'Email address not found in our newsletter list.')
            except Exception as e:
                messages.error(request, 'An error occurred. Please try again.')
        else:
            messages.error(request, 'Please enter a valid email address.')
    
    return redirect(request.META.get('HTTP_REFERER', '/'))