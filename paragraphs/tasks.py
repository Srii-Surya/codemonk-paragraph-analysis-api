from celery import shared_task
from .models import Paragraph

@shared_task
def process_paragraphs(user_id, text):
    paragraphs = text.split("\n\n")

    for para in paragraphs:
        Paragraph.objects.create(
            user_id=user_id,
            content=para
        )