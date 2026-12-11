from django.db import migrations


def update_pickleball_project(apps, schema_editor):
    Project = apps.get_model('MainApp', 'Project')
    Project.objects.filter(slug='pickleball').update(
        title='Rally Pickleball',
        summary=(
            'A Django web app for organizing private pickleball leagues and tournaments, '
            'from player signup and scheduling through scores and standings.'
        ),
        business_problem=(
            "The project began with a Waco organizer's need to coordinate leagues across "
            'player levels, divisions, courts, and multi-week schedules. Discovery notes '
            'called out inflexible participant limits and the need for a four-week league '
            'that could lead into playoffs.'
        ),
        tools_used='Python, Django, Bootstrap 4, PostgreSQL, QR-code generation, Render',
        key_features=(
            'Players join private leagues with codes or QR codes. Organizers configure '
            "beginner, intermediate, or advanced play and women's, men's, mixed, or "
            'scrambled divisions, then generate schedules using team, game, court, and '
            'time settings. Players submit scores; organizers can lock results. Standings '
            'show wins, losses, points, and point differential, with spectator scoreboards '
            'and optional playoff brackets.'
        ),
        contribution=(
            "I built the app around the organizer's workflow, connecting private league "
            'access, flexible setup, schedule generation, score reporting, standings, and '
            'spectator access in a Django web application.'
        ),
        challenge=(
            'A central challenge was making schedules flexible for different team counts, '
            'game totals, courts, weeks, and match times while keeping submitted scores '
            'reliable and lockable.'
        ),
        lessons_learned=(
            'I learned to turn organizer feedback into concrete requirements, especially '
            'around privacy, mobile usability, scheduling constraints, and clear standings.'
        ),
        github_url='https://github.com/allietobin17/Pickleball',
        demo_url='https://pickleball-78qy.onrender.com/',
    )


class Migration(migrations.Migration):

    dependencies = [
        ('MainApp', '0006_update_movie_trailer'),
    ]

    operations = [
        migrations.RunPython(update_pickleball_project, migrations.RunPython.noop),
    ]
