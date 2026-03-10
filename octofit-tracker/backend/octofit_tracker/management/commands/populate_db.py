
from django.core.management.base import BaseCommand
from octofit_tracker.models import Team, User, Activity, Workout, Leaderboard
from django.conf import settings
from pymongo import MongoClient

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        self.stdout.write('Dropping old collections with pymongo...')
        client = MongoClient(settings.DATABASES['default']['CLIENT']['host'])
        db = client[settings.DATABASES['default']['NAME']]
        for coll in ['activity', 'workout', 'leaderboard', 'user', 'team']:
            db[coll].drop()
        self.stdout.write('Old collections dropped.')

        self.stdout.write('Creating teams...')
        marvel = Team.objects.create(name='Marvel')
        dc = Team.objects.create(name='DC')

        self.stdout.write('Creating users...')
        users = [
            User.objects.create(name='Spider-Man', email='spiderman@marvel.com', team=marvel),
            User.objects.create(name='Iron Man', email='ironman@marvel.com', team=marvel),
            User.objects.create(name='Wonder Woman', email='wonderwoman@dc.com', team=dc),
            User.objects.create(name='Batman', email='batman@dc.com', team=dc),
        ]

        self.stdout.write('Creating activities...')
        Activity.objects.create(user=users[0], type='running', points=50)
        Activity.objects.create(user=users[1], type='walking', points=30)
        Activity.objects.create(user=users[2], type='strength', points=40)
        Activity.objects.create(user=users[3], type='running', points=60)

        self.stdout.write('Creating workouts...')
        Workout.objects.create(user=users[0], description='Morning run', duration=30)
        Workout.objects.create(user=users[1], description='Evening walk', duration=45)
        Workout.objects.create(user=users[2], description='Gym session', duration=60)
        Workout.objects.create(user=users[3], description='Night run', duration=35)

        self.stdout.write('Creating leaderboard...')
        Leaderboard.objects.create(team=marvel, total_points=80)
        Leaderboard.objects.create(team=dc, total_points=100)

        self.stdout.write(self.style.SUCCESS('Database populated with test data!'))
