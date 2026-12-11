from django.shortcuts import get_object_or_404, render
from .models import Project


def index(request):
    projects = Project.objects.all()
    return render(request, 'MainApp/index.html', {'projects': projects})


def about(request):
    return render(request, 'MainApp/about.html')


def projects(request):
    return render(request, 'MainApp/projects.html', {
        'projects': Project.objects.all(),
    })


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'MainApp/project_detail.html', {'project': project})


def skills(request):
    return render(request, 'MainApp/skills.html')


def resume(request):
    return render(request, 'MainApp/resume.html')


def contact(request):
    return render(request, 'MainApp/contact.html')