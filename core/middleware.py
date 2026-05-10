from django.utils.deprecation import MiddlewareMixin
from core.models import Tenant

class TenantMiddleware(MiddlewareMixin):
    def process_request(self, request):
        domain = request.get_host().split(':')[0]  # Get domain from the host
        try:
            tenant = Tenant.objects.get(domain=domain)
            request.tenant = tenant
        except Tenant.DoesNotExist:
            request.tenant = None  # Handle invalid or missing tenant