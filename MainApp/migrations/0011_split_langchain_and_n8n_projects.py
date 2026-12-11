from django.db import migrations


def split_projects(apps, schema_editor):
    Project = apps.get_model('MainApp', 'Project')

    Project.objects.update_or_create(
        slug='n8n-job-search-agent',
        defaults={
            'title': 'n8n Job Search Agent',
            'summary': (
                'A chat-based job-search workflow that finds US listings, explains the results, '
                'and logs jobs to Google Sheets without duplicating rows.'
            ),
            'business_problem': (
                'Searching for internships and entry-level roles can mean repeating the same '
                'searches and manually keeping track of listings. This project explores a chat '
                'assistant that can search real Adzuna listings and keep a searchable record '
                'of results.'
            ),
            'tools_used': 'n8n, OpenAI GPT-4o mini, Adzuna API, Google Sheets, JavaScript',
            'key_features': (
                'The chat agent asks for a student’s major, interests, and location, then searches '
                'Adzuna using keywords and optional exact-title or location filters. If the first '
                'search returns no jobs, it can broaden the keywords and retry. A structured '
                'response keeps the chat reply and job data consistent. A separate workflow branch '
                'flattens the results and appends or updates Google Sheets rows by Job ID to avoid '
                'duplicates. Simple Memory keeps conversation context; it is separate from '
                'spreadsheet deduplication.'
            ),
            'contribution': (
                'I built the n8n workflow, connected the chat agent to the Adzuna search tool, '
                'configured structured job results and a JavaScript formatting step, and connected '
                'a Google Sheets branch that matches existing rows by Job ID. I also arranged the '
                'workflow branches so the chat reply still returns when a search has no results.'
            ),
            'challenge': (
                'The main challenge was coordinating two parallel outputs: returning a readable '
                'chat response while logging zero or more jobs. The workflow needs to handle empty '
                'searches without losing the reply and update existing spreadsheet rows rather '
                'than creating duplicates.'
            ),
            'lessons_learned': (
                'I learned how an AI agent combines planning, tools, memory, and feedback; how '
                'structured output and a bounded retry can make tool use more reliable; and why '
                'conversation memory and duplicate prevention are separate problems.'
            ),
            'github_url': '',
            'demo_url': '',
            'display_order': 2,
        },
    )

    Project.objects.filter(slug='langchain-job-search-agent').update(
        title='LangChain Chat Assistant',
        summary=(
            'Two Python examples of a LangChain-powered assistant: one answers a single prompt, '
            'and one supports an ongoing terminal conversation.'
        ),
        business_problem=(
            'The project explores a simple way to ask an AI assistant questions from Python, '
            'including a conversational version that carries earlier messages into later turns.'
        ),
        tools_used='Python, LangChain, LangChain OpenAI, OpenAI GPT-4.1 mini, python-dotenv',
        key_features=(
            'Both scripts create a LangChain agent backed by GPT-4.1 mini and read the API key '
            'from an environment variable. The first sends a sample question and prints one answer. '
            'The second runs an interactive terminal chat, stores user and assistant messages in '
            'chat history, and exits when the user types “bye” or “exit”. The agent is configured '
            'without external tools and uses a concise, professional system prompt.'
        ),
        contribution=(
            'I built two Python versions of the assistant: a single-prompt example and a looping '
            'chat version that passes prior conversation messages back to the agent. I configured '
            'the LangChain model integration and loaded the OpenAI API key from the environment.'
        ),
        challenge=(
            'The interactive version needs to preserve conversational context between turns. '
            'I handled this by keeping the user and assistant messages in chat history and '
            'including that history with each new request.'
        ),
        lessons_learned=(
            'I learned how to create a LangChain agent with a chat model, invoke it with '
            'message-based input, maintain simple in-memory conversation history, and keep an '
            'API key outside the source code using an environment variable.'
        ),
        github_url='https://github.com/allietobin17/langchain_project.git',
        demo_url='',
        display_order=3,
    )

    Project.objects.filter(slug='movie-trailer').update(display_order=4)
    Project.objects.filter(slug='handwritten-digit-classifier').update(display_order=5)
    Project.objects.filter(slug='pickleball').update(display_order=6)


class Migration(migrations.Migration):

    dependencies = [
        ('MainApp', '0010_alter_project_demo_url'),
    ]

    operations = [
        migrations.RunPython(split_projects, migrations.RunPython.noop),
    ]
