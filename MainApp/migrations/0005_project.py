from django.db import migrations, models


def add_class_projects(apps, schema_editor):
    Project = apps.get_model('MainApp', 'Project')
    projects = [
        {
            'title': 'n8n Handyman Agent Workflow',
            'slug': 'n8n-handyman-agent',
            'summary': 'A handyman project built as an n8n agent workflow for the course midterm.',
            'tools_used': 'n8n',
            'display_order': 1,
        },
        {
            'title': 'LangChain Job Search Agent',
            'slug': 'langchain-job-search-agent',
            'summary': 'A job search agent project built with LangChain in class.',
            'tools_used': 'LangChain',
            'display_order': 2,
        },
        {
            'title': 'Movie Trailer Project',
            'slug': 'movie-trailer',
            'summary': 'A movie trailer project created as part of class coursework.',
            'display_order': 3,
        },
        {
            'title': 'Handwritten Digit Classifier',
            'slug': 'handwritten-digit-classifier',
            'summary': 'A machine learning project training a model to recognize handwritten digits from 0 to 9 and reviewing its confusion matrix.',
            'tools_used': 'scikit-learn',
            'key_features': 'Trains a classifier to recognize handwritten digits 0–9 and uses a confusion matrix to show where the model needs more training.',
            'display_order': 4,
        },
        {
            'title': 'Pickleball Project',
            'slug': 'pickleball',
            'summary': 'A pickleball project created for class; project details and link will be added.',
            'display_order': 5,
        },
    ]
    for project in projects:
        Project.objects.get_or_create(slug=project['slug'], defaults=project)


class Migration(migrations.Migration):

    dependencies = [
        ('MainApp', '0004_topic_owner'),
    ]

    operations = [
        migrations.CreateModel(
            name='Project',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=200)),
                ('slug', models.SlugField(unique=True)),
                ('summary', models.CharField(max_length=300)),
                ('business_problem', models.TextField(blank=True)),
                ('tools_used', models.CharField(blank=True, max_length=300)),
                ('key_features', models.TextField(blank=True)),
                ('contribution', models.TextField(blank=True)),
                ('challenge', models.TextField(blank=True)),
                ('lessons_learned', models.TextField(blank=True)),
                ('image', models.ImageField(blank=True, upload_to='project_images/')),
                ('github_url', models.URLField(blank=True)),
                ('demo_url', models.URLField(blank=True)),
                ('display_order', models.PositiveIntegerField(default=0)),
            ],
            options={
                'ordering': ['display_order', 'title'],
            },
        ),
        migrations.RunPython(add_class_projects, migrations.RunPython.noop),
    ]
