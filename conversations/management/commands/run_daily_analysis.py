from django.core.management.base import BaseCommand
from conversations.cron import run_daily_analysis

class Command(BaseCommand):
    help = "Manually runs the daily analysis (Windows friendly)"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Starting manual analysis..."))
        run_daily_analysis()
        self.stdout.write(self.style.SUCCESS("Analysis completed successfully!"))
