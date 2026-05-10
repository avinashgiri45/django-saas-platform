from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from core.models import Project


class Command(BaseCommand):
    help = 'Create default groups and assign permissions'

    def handle(self, *args, **kwargs):
        # Create groups
        admin_group, created = Group.objects.get_or_create(name='Admins')
        manager_group, created = Group.objects.get_or_create(name='Managers')
        user_group, created = Group.objects.get_or_create(name='Users')

        self.stdout.write(self.style.SUCCESS('Groups created successfully'))

        # Assign permissions to groups
        content_type = ContentType.objects.get_for_model(Project)
        permission, created = Permission.objects.get_or_create(
            codename='can_manage_projects',
            name='Can manage projects',
            content_type=content_type,
        )
        
        admin_group.permissions.add(permission)
        manager_group.permissions.add(permission)

        self.stdout.write(self.style.SUCCESS('Permissions assigned successfully'))
