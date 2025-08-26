from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.core.mail import send_mail
from django.conf import settings
from .models import Profile, Skill, Project, BlogPost, ContactMessage
from .forms import ContactForm

def portfolio(request):
    """Main portfolio view - displays all portfolio sections"""
    profile = Profile.objects.first()
    
    # Get skills grouped by category
    skills = {}
    for skill in Skill.objects.all():
        if skill.category not in skills:
            skills[skill.category] = []
        skills[skill.category].append(skill)
    
    # Get featured content
    featured_projects = Project.objects.filter(featured=True)[:3]
    recent_posts = BlogPost.objects.filter(featured=True)[:3]
    
    # Contact form
    contact_form = ContactForm()
    
    context = {
        'profile': profile,
        'skills': skills,
        'featured_projects': featured_projects,
        'recent_posts': recent_posts,
        'contact_form': contact_form,
    }
    
    return render(request, 'index.html', context)

def contact_submit(request):
    """Handle contact form submission"""
    if request.method != 'POST':
        return redirect('portfolio')
    
    form = ContactForm(request.POST)
    if not form.is_valid():
        messages.error(request, 'Please correct the errors below.')
        return _render_portfolio_with_form(request, form)
    
    # Save contact message
    contact_message = form.save()
    
    # Send email notification if configured
    _send_contact_notification(contact_message)
    
    # Handle AJAX vs regular request
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({
            'success': True,
            'message': 'Thank you for your message! I will get back to you soon.'
        })
    
    messages.success(request, 'Thank you for your message! I will get back to you soon.')
    return redirect('portfolio')


def _render_portfolio_with_form(request, form):
    """Helper function to render portfolio with form errors"""
    context = {
        'contact_form': form,
        'profile': Profile.objects.first(),
        'skills': _get_skills_grouped(),
        'featured_projects': Project.objects.filter(featured=True)[:3],
        'recent_posts': BlogPost.objects.filter(featured=True)[:3],
    }
    return render(request, 'index.html', context)


def _get_skills_grouped():
    """Helper function to get skills grouped by category"""
    skills = {}
    for skill in Skill.objects.all():
        if skill.category not in skills:
            skills[skill.category] = []
        skills[skill.category].append(skill)
    return skills


def _send_contact_notification(contact_message):
    """Helper function to send email notification"""
    if not hasattr(settings, 'ADMIN_EMAIL'):
        return
    
    send_mail(
        subject=f'New Contact Message: {contact_message.subject}',
        message=f'''
        New message from your portfolio website:
        
        Name: {contact_message.name}
        Email: {contact_message.email}
        Subject: {contact_message.subject}
        
        Message:
        {contact_message.message}
        ''',
        from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@example.com'),
        recipient_list=[settings.ADMIN_EMAIL],
        fail_silently=True,
    )

def blog_detail(request, slug):
    """Detail view for individual blog posts"""
    post = BlogPost.objects.filter(slug=slug).first()
    if not post:
        messages.error(request, 'Blog post not found.')
        return redirect('portfolio')
    
    context = {
        'post': post,
        'profile': Profile.objects.first(),
    }
    return render(request, 'blog_detail.html', context)


def project_detail(request, pk):
    """Detail view for individual projects"""
    project = Project.objects.filter(pk=pk).first()
    if not project:
        messages.error(request, 'Project not found.')
        return redirect('portfolio')
    
    context = {
        'project': project,
        'profile': Profile.objects.first(),
    }
    return render(request, 'project_detail.html', context)


def resume_download(request):
    """Handle resume download"""
    profile = Profile.objects.first()
    
    if profile and hasattr(profile, 'resume') and profile.resume:
        return redirect(profile.resume.url)
    
    messages.info(request, 'Resume will be available soon! Please contact me directly for now.')
    return redirect('portfolio')

