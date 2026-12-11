from django.db import migrations


def update_handyman_agent(apps, schema_editor):
    Project = apps.get_model('MainApp', 'Project')
    Project.objects.filter(slug='n8n-handyman-agent').update(
        title='Multi-Agent Handyman Workflow',
        summary=(
            'An n8n workflow that turns customer service requests into reviewed, '
            'itemized quotes and proposed appointment times.'
        ),
        business_problem=(
            'A handyman business needs a consistent way to understand free-form service '
            'requests, price work using current service and fee tables, propose appointment '
            'options, and respond to customers without treating a requested time as a '
            'confirmed booking.'
        ),
        tools_used='n8n, OpenAI, Google Forms, Google Sheets, JavaScript, Gmail',
        key_features=(
            'A Google Sheets trigger starts the workflow when a form response arrives. '
            'The Intake Agent classifies the customer’s description against the active '
            'service catalog and can flag unclear requests for clarification. Service, '
            'travel, and urgency fees are looked up from Google Sheets for each quote, '
            'and a calculation step totals the itemized prices. The Scheduling Agent '
            'proposes three appointment options, while the Communications Agent prepares '
            'a customer email. Review paths can notify the owner when clarification or '
            'intervention is needed.'
        ),
        contribution=(
            'I designed and built a multi-agent n8n workflow connecting form intake, '
            'spreadsheet lookups, quote calculation, scheduling suggestions, review '
            'routing, and customer communication.'
        ),
        challenge=(
            'The main challenge was passing reliable structured information between '
            'separate agents while keeping business rules—especially live spreadsheet '
            'pricing and the distinction between proposed and confirmed appointments—clear.'
        ),
        lessons_learned=(
            'I learned to divide a business workflow into focused agent roles, use '
            'spreadsheet data rather than hard-coded prices, route uncertain requests '
            'for human review, and distinguish an appointment suggestion from a booking.'
        ),
        demo_url=(
            'https://baylor0-my.sharepoint.com/:v:/r/personal/allie_tobin1_baylor_edu/'
            'Documents/Attachments/Video%20Project%201.mp4?d=w09f729b2d9fc45c79dbbb1579eb716d1'
            '&csf=1&web=1&e=KYqhvj'
            '&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJTdHJlYW1XZWJBcHAiLCJyZWZlcnJhbFZpZXciOiJTaGFyZURpYWxvZy1MaW5rIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXcifX0%3D'
        ),
    )


class Migration(migrations.Migration):

    dependencies = [
        ('MainApp', '0008_update_job_search_agent'),
    ]

    operations = [
        migrations.RunPython(update_handyman_agent, migrations.RunPython.noop),
    ]
