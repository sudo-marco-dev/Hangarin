import random
from django.core.management.base import BaseCommand
from django.utils import timezone
from faker import Faker

from hangarin.models import Priority, Category, Task, Note, SubTask, STATUS_CHOICES

fake = Faker()


class Command(BaseCommand):
    help = 'Seeds the database with sample Priority, Category, Task, Note, and SubTask data.'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding data...')

        # ── Priorities ────────────────────────────────────────────────────────
        priority_names = ['High', 'Medium', 'Low', 'Critical', 'Optional']
        priorities = []
        for name in priority_names:
            obj, created = Priority.objects.get_or_create(name=name)
            priorities.append(obj)
            if created:
                self.stdout.write(f'  Created Priority: {name}')

        # ── Categories ────────────────────────────────────────────────────────
        category_names = ['Work', 'School', 'Personal', 'Finance', 'Projects']
        categories = []
        for name in category_names:
            obj, created = Category.objects.get_or_create(name=name)
            categories.append(obj)
            if created:
                self.stdout.write(f'  Created Category: {name}')

        # ── Tasks (10) ────────────────────────────────────────────────────────
        statuses = [choice[0] for choice in STATUS_CHOICES]

        for i in range(10):
            task = Task.objects.create(
                title=fake.sentence(nb_words=5).rstrip('.'),
                description=fake.paragraph(nb_sentences=3),
                deadline=timezone.make_aware(fake.date_time_this_month()),
                status=random.choice(statuses),
                category=random.choice(categories),
                priority=random.choice(priorities),
            )
            self.stdout.write(f'  Created Task: {task.title}')

            # ── Notes (1–2 per Task) ──────────────────────────────────────────
            note_count = random.randint(1, 2)
            for _ in range(note_count):
                Note.objects.create(
                    task=task,
                    content=fake.paragraph(nb_sentences=2),
                )

            # ── SubTasks (2–3 per Task) ───────────────────────────────────────
            subtask_count = random.randint(2, 3)
            for j in range(subtask_count):
                SubTask.objects.create(
                    parent_task=task,
                    title=fake.sentence(nb_words=4).rstrip('.'),
                    status=random.choice(statuses),
                )

        self.stdout.write(self.style.SUCCESS(
            f'\nSeeding complete! '
            f'{len(priorities)} priorities, {len(categories)} categories, '
            f'10 tasks created with notes and subtasks.'
        ))
