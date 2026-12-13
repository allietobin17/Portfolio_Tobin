from django.db import migrations


def update_project_writeups(apps, schema_editor):
    Project = apps.get_model('MainApp', 'Project')
    updates = {
        'n8n-handyman-agent': {
            'title': 'Multi-Agent Handyman Workflow',
            'summary': (
                'An AI workflow that processes customer service requests, calculates quotes, '
                'suggests appointment times, and sends emails.'
            ),
            'business_problem': (
                'Handyman businesses spend time reviewing requests, calculating prices, and '
                'scheduling appointments. This project was designed to automate these tasks '
                'and make customer service faster and more consistent.'
            ),
            'tools_used': 'n8n, OpenAI, Google Forms, Google Sheets, JavaScript, Gmail',
            'key_features': (
                'Collects customer requests through Google Forms, uses AI to identify the '
                'service needed, calculates quotes using service, travel, and urgency fees, '
                'suggests appointment times, sends customer emails, and flags requests that '
                'need review.'
            ),
            'contribution': (
                'I built the workflow in n8n, configured the AI agents, connected the Google '
                'services, and set up the pricing and scheduling logic. I tested different '
                'customer requests and urgency levels.'
            ),
            'challenge': (
                'Making sure information passed correctly between agents and that prices came '
                'from Google Sheets instead of being made up by AI.'
            ),
            'lessons_learned': (
                'I learned how to connect multiple AI agents, automate business tasks, use '
                'external data, and test workflows.'
            ),
        },
        'n8n-job-search-agent': {
            'title': 'n8n Job Search Agent',
            'summary': (
                'An AI assistant that searches for job listings and organizes the results in '
                'Google Sheets.'
            ),
            'business_problem': (
                'Job seekers often spend a lot of time searching different job boards and '
                'keeping track of opportunities. This project was designed to make searching '
                'for jobs and internships easier.'
            ),
            'tools_used': 'n8n, OpenAI GPT-4o Mini, Adzuna API, Google Sheets, JavaScript',
            'key_features': (
                'Searches for jobs and internships based on user interests and location, '
                'retrieves real job listings through the Adzuna API, broadens searches when '
                'no results are found, uses conversation history for follow-up questions, and '
                'records job details in Google Sheets using job IDs to avoid duplicates.'
            ),
            'contribution': (
                'I set up the AI agent, connected the Adzuna API and Google Sheets, and used '
                'JavaScript to organize the job listings. I tested searches using different '
                'keywords and locations.'
            ),
            'challenge': (
                'Getting the API to return relevant jobs was challenging because some searches '
                'returned no results or unrelated listings. I had to troubleshoot the search '
                'parameters.'
            ),
            'lessons_learned': (
                'I learned how to connect APIs to AI agents, work with JSON data, and automate '
                'the collection and organization of information.'
            ),
        },
        'langchain-job-search-agent': {
            'title': 'LangChain Chat Assistant',
            'summary': (
                'A Python-based AI assistant that answers questions and supports ongoing '
                'conversations.'
            ),
            'business_problem': (
                'AI assistants can help people find information and answer common questions '
                'more quickly. This project demonstrates how a chatbot can be integrated into '
                'a Python application.'
            ),
            'tools_used': (
                'Python, LangChain, LangChain OpenAI, OpenAI GPT-4.1 Mini, VS Code, GitHub'
            ),
            'key_features': (
                'Connects a Python application to an OpenAI model, answers a single user '
                'question, supports ongoing conversations in the terminal, uses conversation '
                'history to understand follow-up questions, and applies custom instructions to '
                'guide the assistant’s responses.'
            ),
            'contribution': (
                'I created two Python programs, one that answers a single question and another '
                'that supports an ongoing conversation. I configured the AI model and set up '
                'the conversation logic.'
            ),
            'challenge': (
                'Setting up the Python environment and getting the required packages and API '
                'connection to work correctly.'
            ),
            'lessons_learned': (
                'I learned how to use LangChain, connect a language model to Python, manage '
                'conversation history, and guide AI responses with system instructions.'
            ),
        },
        'movie-trailer': {
            'title': 'Rush the River',
            'summary': (
                'An AI-generated movie trailer and promotional campaign featuring Roman-style '
                'warriors and a modern college setting.'
            ),
            'business_problem': (
                'Creating movie trailers and promotional materials can take a lot of time and '
                'money. This project explored how generative AI can help teams develop creative '
                'content and present a movie idea.'
            ),
            'tools_used': (
                'Generative AI, AI image generation, AI video generation, prompt engineering'
            ),
            'key_features': (
                'An original movie concept created by Team Charlie, AI-generated characters '
                'based on team members, movie posters and a short promotional trailer, a '
                'Roman-inspired setting and modern college scene, and revised prompts to '
                'improve visual consistency.'
            ),
            'contribution': (
                'I worked with my team to develop the movie idea, create AI-generated visuals, '
                'and improve the prompts used to generate our content.'
            ),
            'challenge': (
                'Getting the AI-generated characters and scenes to match our movie idea and '
                'look consistent throughout the project.'
            ),
            'lessons_learned': (
                'I learned how generative AI can be used for marketing, storytelling, and '
                'creative projects. I also learned how changing a prompt can improve '
                'AI-generated content.'
            ),
        },
        'handwritten-digit-classifier': {
            'title': 'Handwritten Digit Classifier',
            'summary': (
                'A machine learning model that identifies handwritten numbers using the '
                'k-nearest neighbors algorithm.'
            ),
            'business_problem': (
                'Businesses often need to enter information from handwritten forms and '
                'documents. This can take time and lead to errors. This project demonstrates '
                'how machine learning can help recognize handwritten numbers.'
            ),
            'tools_used': (
                'Python, Scikit-learn, Pandas, Matplotlib, Seaborn, VS Code, GitHub'
            ),
            'key_features': (
                'Recognizes handwritten digits from zero to nine, uses a k-nearest neighbors '
                'classification model, trains and tests the model using digit data, displays '
                'examples of handwritten digits, and uses a confusion matrix to compare '
                'predictions with actual results.'
            ),
            'contribution': (
                'I developed a Python program to load the digit data, train the model, make '
                'predictions, and visualize the results using a confusion matrix.'
            ),
            'challenge': (
                'Understanding how the model made predictions and how to use the confusion '
                'matrix to identify incorrect classifications.'
            ),
            'lessons_learned': (
                'I learned the basics of supervised machine learning, how to train and test a '
                'model, and how to evaluate its performance using data visualizations.'
            ),
            'github_url': 'https://github.com/allietobin17/machinelearning_project.git',
        },
        'pickleball': {
            'title': 'Rally Pickleball',
            'summary': (
                'A Django web application that helps organize pickleball leagues, schedules, '
                'scores, and standings.'
            ),
            'business_problem': (
                'A local pickleball director needed a more flexible way to manage leagues and '
                'tournaments. Existing software limited the number of games and made '
                'scheduling and tracking results difficult.'
            ),
            'tools_used': (
                'Python, Django, HTML, Bootstrap 4, QR code generation, Render, VS Code'
            ),
            'key_features': (
                'User registration, login, and private league dashboards; league creation '
                'with skill levels and divisions; automated team creation and round-robin '
                'scheduling; customizable numbers of games, courts, and weeks; player join '
                'codes and spectator QR codes; score entry, score locking, and team standings; '
                'and administrator and co-administrator controls.'
            ),
            'contribution': (
                'I gathered requirements from a local pickleball director and used them to '
                'develop the web application. I worked on the league setup, user access, '
                'scheduling, and score tracking features.'
            ),
            'challenge': (
                'Turning the director’s requirements into working features, especially '
                'creating schedules that account for teams, courts, games, and league duration.'
            ),
            'lessons_learned': (
                'I learned how to gather business requirements, build a web application with '
                'Django, manage user access, and turn real-world needs into software features.'
            ),
        },
    }

    for slug, fields in updates.items():
        Project.objects.filter(slug=slug).update(**fields)

    Project.objects.update_or_create(
        slug='moas-ambassador-chatbot',
        defaults={
            'title': 'MOAS Ambassador Chatbot',
            'summary': (
                'A customized AI chatbot that helps students participating in Model '
                'Organization of American States (MOAS).'
            ),
            'business_problem': (
                'MOAS participants often need to review official documents, learn '
                'parliamentary procedures, and prepare for debates. This chatbot was created '
                'to make that information easier to find and understand.'
            ),
            'tools_used': (
                'OpenAI ChatGPT, Custom GPTs, prompt engineering, document-based knowledge '
                'sources'
            ),
            'key_features': (
                'Uses five OAS-related documents as knowledge sources, answers questions '
                'about OAS principles and parliamentary procedure, helps students prepare '
                'speeches, resolutions, and debate arguments, and uses a professional, '
                'diplomatic style with instructions to avoid unsupported answers.'
            ),
            'contribution': (
                'I created and configured the chatbot, selected the knowledge documents, '
                'wrote its custom instructions, and developed conversation starters for '
                'MOAS participants.'
            ),
            'challenge': (
                'Writing instructions that allowed the chatbot to provide helpful answers '
                'while staying accurate and avoiding unsupported information.'
            ),
            'lessons_learned': (
                'I learned how to create a customized AI chatbot, use documents as knowledge '
                'sources, and write instructions that improve the quality and reliability of '
                'responses.'
            ),
            'github_url': '',
            'demo_url': (
                'https://chatgpt.com/share/6a94e61e-5224-83ea-891f-71d48f089db5'
            ),
            'display_order': 7,
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ('MainApp', '0012_update_digit_classifier'),
    ]

    operations = [
        migrations.RunPython(update_project_writeups, migrations.RunPython.noop),
    ]
