from django.test import TestCase
from django.urls import reverse

from .models import Project


class PortfolioPagesTests(TestCase):
    def test_portfolio_pages_render(self):
        for page_name in ('index', 'about', 'projects', 'skills', 'resume', 'contact'):
            with self.subTest(page=page_name):
                response = self.client.get(reverse('MainApp:' + page_name))
                self.assertEqual(response.status_code, 200)

    def test_chatbase_embed_is_included_once_on_every_page(self):
        page_urls = [
            reverse('MainApp:' + page_name)
            for page_name in ('index', 'about', 'projects', 'skills', 'resume', 'contact')
        ]
        page_urls.append(
            Project.objects.get(slug='langchain-job-search-agent').get_absolute_url()
        )

        for url in page_urls:
            with self.subTest(url=url):
                response = self.client.get(url)
                self.assertEqual(response.status_code, 200)
                content = response.content.decode()
                self.assertIn(
                    'script.src="https://www.chatbase.co/embed.min.js"',
                    content,
                )
                self.assertEqual(content.count('script.id="uq3pShEJou6ZZFDCyoDqb"'), 1)
                self.assertIn('</script>\n</body>', content)

    def test_resume_page_includes_resume_content_and_download(self):
        response = self.client.get(reverse('MainApp:resume'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Alexandra')
        self.assertContains(response, 'Finance and Management Information Systems')
        self.assertContains(response, 'Baylor University')
        self.assertContains(response, 'Buffalo Grove Park District')
        self.assertContains(response, 'Download resume')
        self.assertContains(response, 'Alexandra-Tobin-Resume.docx')

    def test_skills_page_links_to_langchain_repository(self):
        response = self.client.get(reverse('MainApp:skills'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Programming &amp; Web Development')
        self.assertContains(response, 'Artificial Intelligence')
        self.assertContains(response, 'Machine Learning &amp; Data Analytics')
        self.assertContains(response, 'Business Requirements Analysis')
        self.assertContains(response, 'Technical Troubleshooting')
        self.assertContains(response, 'Google Sheets')
        self.assertContains(response, 'VSCode')
        self.assertNotContains(response, 'Agent project focused on job search.')
        self.assertContains(
            response,
            'href="https://github.com/allietobin17/langchain_project.git"',
        )
        self.assertContains(response, 'View GitHub project')

    def test_contact_page_shows_emails_and_linkedin(self):
        response = self.client.get(reverse('MainApp:contact'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'href="mailto:allie_tobin1@baylor.edu"')
        self.assertContains(response, 'href="mailto:allietoberson17@gmail.com"')
        self.assertContains(response, 'href="https://www.linkedin.com/in/allie-tobin"')
        self.assertContains(response, 'www.linkedin.com/in/allie-tobin')

    def test_login_admin_and_learning_log_routes_are_not_exposed(self):
        private_routes = (
            '/admin/',
            '/users/login/',
            '/users/logout/',
            '/users/register/',
            '/topics/',
            '/new_topic/',
            '/new_entry/1/',
            '/edit_entry/1/',
        )
        for route in private_routes:
            with self.subTest(route=route):
                self.assertEqual(self.client.get(route).status_code, 404)

    def test_homepage_lists_the_current_class_projects(self):
        response = self.client.get(reverse('MainApp:index'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Multi-Agent Handyman Workflow')
        self.assertContains(response, 'n8n Job Search Agent')
        self.assertContains(response, 'LangChain Chat Assistant')
        self.assertContains(response, 'Rush the River')
        self.assertContains(response, 'Handwritten Digit Classifier')
        self.assertContains(response, 'Rally Pickleball')
        self.assertContains(response, 'MOAS Ambassador Chatbot')
        self.assertNotContains(response, 'Campus SkillSwap')

    def test_project_detail_includes_required_sections(self):
        project = Project.objects.get(slug='pickleball')

        response = self.client.get(project.get_absolute_url())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Business problem')
        self.assertContains(response, 'Tools used')
        self.assertContains(response, 'Key features')
        self.assertContains(response, 'Your role / contribution')
        self.assertContains(response, 'Biggest challenge')
        self.assertContains(response, 'What I learned')
        self.assertContains(response, 'PROJECT VISUALS')
        self.assertContains(response, 'player join codes and spectator QR codes')
        self.assertContains(response, 'A local pickleball director')
        self.assertContains(
            response,
            'src="/static/MainApp/images/rally-pickleball-dashboard.png"',
            html=False,
        )
        self.assertContains(
            response,
            'src="/static/MainApp/images/rally-pickleball-league-schedule.png"',
            html=False,
        )
        self.assertContains(
            response,
            'src="/static/MainApp/images/rally-pickleball-schedule-standings.png"',
            html=False,
        )
        self.assertContains(response, 'href="https://github.com/allietobin17/Pickleball"')
        self.assertContains(response, 'href="https://pickleball-78qy.onrender.com/"')

    def test_movie_trailer_is_embedded_with_playback_controls(self):
        project = Project.objects.get(slug='movie-trailer')

        response = self.client.get(project.get_absolute_url())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Rush the River')
        self.assertContains(response, '<video', html=False)
        self.assertContains(response, 'controls', html=False)
        self.assertContains(
            response,
            '<source src="/static/MainApp/videos/rush-the-river.mp4" type="video/mp4">',
            html=False,
        )
        self.assertContains(response, 'AI image generation')
        self.assertContains(response, 'Initial concept')
        self.assertContains(response, 'Revised poster')
        self.assertContains(
            response,
            'src="/static/MainApp/images/blackwater-regatta-poster.png"',
            html=False,
        )
        self.assertContains(
            response,
            'src="/static/MainApp/images/rush-the-river-poster.png"',
            html=False,
        )

    def test_job_search_agent_displays_workflow_visual_and_demo(self):
        project = Project.objects.get(slug='n8n-job-search-agent')

        response = self.client.get(project.get_absolute_url())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'n8n Job Search Agent')
        self.assertContains(response, 'Adzuna')
        self.assertContains(response, 'Google Sheets')
        self.assertContains(
            response,
            'src="/static/MainApp/images/job-search-agent-workflow.png"',
            html=False,
        )
        self.assertContains(response, '<video', html=False)
        self.assertContains(response, 'controls', html=False)
        self.assertContains(
            response,
            '<source src="/static/MainApp/videos/job-search-agent-demo.mp4" type="video/mp4">',
            html=False,
        )

    def test_langchain_chat_assistant_has_project_details_and_github_link(self):
        project = Project.objects.get(slug='langchain-job-search-agent')

        response = self.client.get(project.get_absolute_url())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'LangChain Chat Assistant')
        self.assertContains(response, 'single user question')
        self.assertContains(response, 'Python, LangChain, LangChain OpenAI')
        self.assertContains(response, 'conversation history')
        self.assertContains(
            response,
            'src="/static/MainApp/images/langchain-chat-assistant.png"',
            html=False,
        )
        self.assertContains(
            response,
            'src="/static/MainApp/images/langchain-agent-terminal.png"',
            html=False,
        )
        self.assertContains(
            response,
            'href="https://github.com/allietobin17/langchain_project.git"',
        )
        self.assertNotContains(response, '<video', html=False)

    def test_digit_classifier_has_project_details_and_repository_link(self):
        project = Project.objects.get(slug='handwritten-digit-classifier')

        response = self.client.get(project.get_absolute_url())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Handwritten Digit Classifier')
        self.assertContains(response, 'k-nearest neighbors')
        self.assertContains(response, 'confusion matrix')
        self.assertContains(response, 'Python, Scikit-learn, Pandas')
        self.assertContains(
            response,
            'href="https://github.com/allietobin17/machinelearning_project.git"',
        )
        self.assertContains(
            response,
            'src="/static/MainApp/images/handwritten-digit-examples.png"',
            html=False,
        )
        self.assertContains(
            response,
            'src="/static/MainApp/images/handwritten-digit-confusion-matrix.png"',
            html=False,
        )

    def test_moas_chatbot_has_project_details_visuals_and_shared_conversation(self):
        project = Project.objects.get(slug='moas-ambassador-chatbot')

        response = self.client.get(project.get_absolute_url())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'MOAS Ambassador Chatbot')
        self.assertContains(response, 'five OAS-related documents')
        self.assertContains(response, 'parliamentary procedure')
        self.assertContains(
            response,
            'src="/static/MainApp/images/moas-chatbot-knowledge-sources.png"',
            html=False,
        )
        self.assertContains(
            response,
            'src="/static/MainApp/images/moas-chatbot-configuration.png"',
            html=False,
        )
        self.assertContains(
            response,
            'href="https://chatgpt.com/share/6a94e61e-5224-83ea-891f-71d48f089db5"',
        )
        self.assertContains(response, 'shared ChatGPT conversation')

    def test_handyman_agent_displays_workflow_and_video_link(self):
        project = Project.objects.get(slug='n8n-handyman-agent')

        response = self.client.get(project.get_absolute_url())

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Multi-Agent Handyman Workflow')
        self.assertContains(response, 'suggests appointment times')
        self.assertContains(response, 'flags requests that need review')
        self.assertContains(
            response,
            'src="/static/MainApp/images/handyman-agent-workflow.png"',
            html=False,
        )
        self.assertContains(response, 'Watch video demo')
        self.assertContains(
            response,
            'https://baylor0-my.sharepoint.com/:v:/r/personal/allie_tobin1_baylor_edu/',
            html=False,
        )
