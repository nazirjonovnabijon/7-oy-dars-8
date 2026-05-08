from django.contrib import admin
from .models import Field, Job, Comment, LikedJobs, Author, Company


@admin.register(Field)
class FieldAdmin(admin.ModelAdmin):
    list_display = ['name', 'created']
    search_fields = ['name']


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ['name', 'adress']
    search_fields = ['name']


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'living_status', 'age']
    search_fields = ['full_name']
    list_filter = ['living_status']
    fieldsets = [
        (
            'Asosiy',
            {
                'fields': ['full_name', 'living_status']
            },
        ),
        (
            'Qo\'shimcha',
            {
                'fields': ['adress', 'age'],
                'classes': ['collapse'],
            },
        ),
        (
            'Vafot',
            {
                'fields': ['died_year'],
                'classes': ['collapse'],
            },
        ),
    ]


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['name', 'salary', 'company', 'field', 'created']
    search_fields = ['name', 'description']
    list_filter = ['field', 'company']
    fieldsets = [
        (
            'Asosiy',
            {
                'fields': ['name', 'description']
            },
        ),
        (
            'Narxlar',
            {
                'fields': ['salary'],
                'classes': ['collapse'],
            },
        ),
        (
            'Medialar',
            {
                'fields': ['image', 'videos'],
                'classes': ['collapse'],
            },
        ),
        (
            'Qolganlari',
            {
                'fields': ['address', 'field', 'author', 'company'],
                'classes': ['collapse'],
            },
        ),
    ]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'job', 'created', 'edited']
    search_fields = ['text', 'user__username']
    list_filter = ['edited']


@admin.register(LikedJobs)
class LikedJobsAdmin(admin.ModelAdmin):
    list_display = ['user', 'job']
    search_fields = ['user__username', 'job__name']