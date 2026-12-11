from django.conf import settings


def chatbase_chatbot_id(request):
    return {'CHATBASE_CHATBOT_ID': settings.CHATBASE_CHATBOT_ID}
