from django.core.management.base import BaseCommand
from core.models import Tenant, User


class Command(BaseCommand):
    help = 'Create a test tenant and assign users to it'

    def add_arguments(self, parser):
        parser.add_argument('--username', type=str, help='Username to assign to tenant')
        parser.add_argument('--tenant-name', type=str, default='Test Tenant', help='Tenant name')
        parser.add_argument('--domain', type=str, default='test-tenant.localhost', help='Tenant domain')

    def handle(self, *args, **options):
        # Create or get tenant
        tenant_name = options['tenant_name']
        domain = options['domain']
        
        tenant, created = Tenant.objects.get_or_create(
            domain=domain,
            defaults={'name': tenant_name, 'is_active': True}
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS(f'✓ Created tenant: {tenant.name}'))
        else:
            self.stdout.write(self.style.WARNING(f'~ Tenant already exists: {tenant.name}'))
        
        # Assign user to tenant if provided
        username = options.get('username')
        if username:
            try:
                user = User.objects.get(username=username)
                user.tenant = tenant
                user.save()
                self.stdout.write(self.style.SUCCESS(f'✓ Assigned user "{username}" to tenant "{tenant.name}"'))
            except User.DoesNotExist:
                self.stdout.write(self.style.ERROR(f'✗ User "{username}" not found'))
        
        self.stdout.write(self.style.SUCCESS('Done!'))
