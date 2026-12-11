from django.db import migrations


def update_job_search_agent(apps, schema_editor):
    Project = apps.get_model('MainApp', 'Project')
    Project.objects.filter(slug='langchain-job-search-agent').update(
        title='n8n Job Search Agent',
        summary=(
            'A chat-based job-search workflow that finds US listings, explains the results, '
            'and logs jobs to Google Sheets without duplicating rows.'
        ),
        business_problem=(
            'Searching for internships and entry-level roles can mean repeating the same '
            'searches and manually keeping track of listings. This project explores a chat '
            'assistant that can search real Adzuna listings and keep a searchable record '
            'of results.'
        ),
        tools_used=(
            'n8n, OpenAI GPT-4o mini, Adzuna API, Google Sheets, JavaScript'
        ),
        key_features=(
            'The chat agent asks for a student’s major, interests, and location, then searches '
            'Adzuna using keywords and optional exact-title or location filters. If the first '
            'search returns no jobs, it can broaden the keywords and retry. A structured '
            'response keeps the chat reply and job data consistent. A separate workflow branch '
            'flattens the results and appends or updates Google Sheets rows by Job ID to avoid '
            'duplicates. Simple Memory keeps conversation context; it is separate from '
            'spreadsheet deduplication.'
        ),
        contribution=(
            'I built the n8n workflow, connected the chat agent to the Adzuna search tool, '
            'configured structured job results and a JavaScript formatting step, and connected '
            'a Google Sheets branch that matches existing rows by Job ID. I also arranged the '
            'workflow branches so the chat reply still returns when a search has no results.'
        ),
        challenge=(
            'The main challenge was coordinating two parallel outputs: returning a readable '
            'chat response while logging zero or more jobs. The workflow needs to handle empty '
            'searches without losing the reply and update existing spreadsheet rows rather '
            'than creating duplicates.'
        ),
        lessons_learned=(
            'I learned how an AI agent combines planning, tools, memory, and feedback; how '
            'structured output and a bounded retry can make tool use more reliable; and why '
            'conversation memory and duplicate prevention are separate problems.'
        ),
        demo_url='',
    )


class Migration(migrations.Migration):

    dependencies = [
        ('MainApp', '0007_update_pickleball_project'),
    ]

    operations = [
        migrations.RunPython(update_job_search_agent, migrations.RunPython.noop),
    ]
