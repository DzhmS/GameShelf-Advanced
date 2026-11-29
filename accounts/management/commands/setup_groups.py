from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import Group, Permission
from django.db import transaction



class Command(BaseCommand):
    help = "Create Editors and Moderators groups with permissions."

    @transaction.atomic
    def handle(self, *args, **options):
        editors_group, created = Group.objects.get_or_create(
            name="Editors"
        )

        moderators_group, created = Group.objects.get_or_create(
            name="Moderators"
        )



        editor_permissions = Permission.objects.filter(
            content_type__app_label='games',
            content_type__model='game',
            codename__in=[
                'add_game',
                'change_game',
                'delete_game',
                'view_game',
            ]
        )




        moderator_permissions = Permission.objects.filter(
            content_type__app_label='reviews',
            content_type__model='review',
            codename__in=[
                'change_review',
                'delete_review',
                'view_review',
            ]
        )




        if editor_permissions.count() != 4:
            raise CommandError("Expected 4 Editor permissions.")

        if moderator_permissions.count() != 3:
            raise CommandError("Expected 3 Moderator permissions.")

        editors_group.permissions.set(editor_permissions)
        moderators_group.permissions.set(moderator_permissions)

        self.stdout.write(
            self.style.SUCCESS(
                "Editors and Moderators permissions configured successfully!"
            )
        )






