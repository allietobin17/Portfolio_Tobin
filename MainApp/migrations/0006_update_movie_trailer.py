from django.db import migrations


def update_movie_trailer(apps, schema_editor):
    Project = apps.get_model('MainApp', 'Project')
    Project.objects.filter(slug='movie-trailer').update(
        title='Rush the River',
        summary=(
            'A class movie trailer for Rush the River, with a Roman setting, '
            'warrior characters, and a modern college scene for team Charlie.'
        ),
        business_problem=(
            "The goal was to create visuals that fit the movie's Roman setting, "
            "its warrior characters, and the team's identity."
        ),
        tools_used='Generative AI for visual development',
        key_features=(
            'Visual concepts include a Roman setting with Roman warrior characters '
            'and a modern college scene featuring team Charlie.'
        ),
        contribution=(
            'Prompts were refined to specify the Roman setting, warrior look, '
            'correct movie title, and team name Charlie.'
        ),
        challenge=(
            'Initial visuals used the wrong title and depicted a modern rowing movie. '
            'Another college scene added Greek letters even though team Charlie does not use them.'
        ),
        lessons_learned=(
            'More specific prompt details about setting, characters, title, and team '
            'identity improved alignment with the movie concept.'
        ),
    )


class Migration(migrations.Migration):

    dependencies = [
        ('MainApp', '0005_project'),
    ]

    operations = [
        migrations.RunPython(update_movie_trailer, migrations.RunPython.noop),
    ]
