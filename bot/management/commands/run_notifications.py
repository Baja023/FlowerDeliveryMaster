from django.core.management.base import BaseCommand
from bot.notification.notification_worker import main as worker_main

class Command(BaseCommand):
    help = "Run notifications worker"

    def handle(self, *args, **opts):
        worker_main()