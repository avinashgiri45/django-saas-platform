from django.contrib import admin
from core.models import Tenant, Project, Plan, Subscription, User

@admin.register(Tenant)
class TenantAdmin(admin.ModelAdmin):
    list_display = ('name', 'domain', 'created_at', 'is_active', 'stripe_customer_id')
    search_fields = ('name', 'domain', 'stripe_customer_id')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'tenant', 'created_at')
    search_fields = ('name', 'tenant__name')

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(tenant=request.tenant)

@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'currency', 'billing_interval', 'is_active')
    list_filter = ('is_active', 'billing_interval', 'currency')
    search_fields = ('name', 'stripe_price_id')

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('tenant', 'plan', 'status', 'current_period_end')
    list_filter = ('status', 'created_at')
    search_fields = ('tenant__name', 'stripe_subscription_id')
    readonly_fields = ('stripe_subscription_id', 'created_at', 'updated_at')

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'tenant', 'role', 'is_staff')
    list_filter = ('role', 'is_staff', 'is_superuser')
    search_fields = ('username', 'email', 'tenant__name')
