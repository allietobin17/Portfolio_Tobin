from django.db import models
from django.conf import settings
from django.urls import reverse

# Create your models here.


class Project(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    summary = models.CharField(max_length=300)
    business_problem = models.TextField(blank=True)
    tools_used = models.CharField(max_length=300, blank=True)
    key_features = models.TextField(blank=True)
    contribution = models.TextField(blank=True)
    challenge = models.TextField(blank=True)
    lessons_learned = models.TextField(blank=True)
    image = models.ImageField(upload_to='project_images/', blank=True)
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True, max_length=500)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'title']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('MainApp:project_detail', kwargs={'slug': self.slug})


class Topic(models.Model):
    text = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return self.text

class Entry(models.Model):
    topic = models.ForeignKey(Topic,on_delete=models.CASCADE)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "entries"

    def __str__(self):
            return f"{self.text[:50]}..."