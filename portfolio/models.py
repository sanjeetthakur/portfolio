from django.db import models
from django.core.validators import URLValidator
from django.utils import timezone

class Profile(models.Model):
    name = models.CharField(max_length=100, default="Ironfolio")
    title = models.CharField(max_length=200, default="A Modern Portfolio for Standout Developers")
    bio = models.TextField(default="Showcase your skills, projects, and personality with a clean, concise, and market-ready design. Built for impact and clarity.")
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True, help_text="Upload your resume (PDF recommended)")
    
    # About section fields
    about_title = models.CharField(max_length=200, default="Creative Developer & Problem Solver", help_text="Title for about section")
    about_heading = models.CharField(max_length=200, default="Passionate About Creating Digital Experiences", help_text="Main heading in about section")
    about_description = models.TextField(default="I'm a dedicated developer with a passion for creating innovative digital solutions. With expertise in modern web technologies, I transform ideas into compelling user experiences.", help_text="About section description")
    about_image = models.ImageField(upload_to='about/', blank=True, null=True, help_text="Image for about section")
    
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    location = models.CharField(max_length=100, blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    projects_completed = models.IntegerField(default=50)
    years_experience = models.IntegerField(default=3)
    
    def __str__(self):
        return self.name

class Skill(models.Model):
    SKILL_CATEGORIES = [
        ('frontend', 'Frontend'),
        ('backend', 'Backend'),
        ('database', 'Database'),
        ('tools', 'Tools'),
    ]
    
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20, choices=SKILL_CATEGORIES)
    description = models.TextField()
    icon_class = models.CharField(max_length=100, help_text="FontAwesome icon class (e.g., 'fab fa-html5')")
    proficiency = models.IntegerField(default=80, help_text="Proficiency percentage (0-100)")
    
    def __str__(self):
        return f"{self.name} ({self.category})"

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    technologies = models.CharField(max_length=500, help_text="Comma-separated list of technologies")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    created_date = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-created_date']
    
    def __str__(self):
        return self.title
    
    def get_technologies_list(self):
        return [tech.strip() for tech in self.technologies.split(',') if tech.strip()]

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    excerpt = models.TextField(max_length=300)
    content = models.TextField()
    image = models.ImageField(upload_to='blog/', blank=True, null=True)
    published_date = models.DateTimeField(default=timezone.now)
    read_time = models.IntegerField(default=5, help_text="Estimated read time in minutes")
    featured = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_date']
    
    def __str__(self):
        return f"Message from {self.name} - {self.subject}"
