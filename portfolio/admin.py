from django.contrib import admin
from .models import Profile, Skill, Project, BlogPost, ContactMessage 

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email', 'projects_completed', 'years_experience']
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'title', 'bio', 'profile_image', 'resume')
        }),
        ('About Section', {
            'fields': ('about_title', 'about_heading', 'about_description', 'about_image')
        }),
        ('Contact Info', {
            'fields': ('email', 'phone', 'location')
        }),
        ('Social Media', {
            'fields': ('github_url', 'linkedin_url', 'twitter_url', 'instagram_url')
        }),
        ('Stats', {
            'fields': ('projects_completed', 'years_experience')
        }),
    )

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency']
    list_filter = ['category']
    list_editable = ['proficiency']
    ordering = ['category', 'name']

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'featured', 'created_date']
    list_filter = ['featured', 'created_date']
    list_editable = ['featured']
    search_fields = ['title', 'description', 'technologies']
    prepopulated_fields = {}
    ordering = ['-created_date']

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'published_date', 'read_time', 'featured']
    list_filter = ['featured', 'published_date']
    list_editable = ['featured']
    search_fields = ['title', 'excerpt', 'content']
    prepopulated_fields = {'slug': ('title',)}
    ordering = ['-published_date']

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_date', 'is_read']
    list_filter = ['is_read', 'created_date']
    list_editable = ['is_read']
    search_fields = ['name', 'email', 'subject']
    readonly_fields = ['created_date']
    ordering = ['-created_date']
