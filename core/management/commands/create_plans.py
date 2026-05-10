from django.core.management.base import BaseCommand
from core.models import Plan


class Command(BaseCommand):
    help = 'Create sample subscription plans'

    def handle(self, *args, **kwargs):
        plans_data = [
            {
                'name': 'Starter',
                'description': 'Perfect for small teams',
                'stripe_price_id': 'price_starter_monthly',  # Replace with real Stripe price ID
                'stripe_product_id': 'prod_starter',  # Replace with real Stripe product ID
                'price': 9.99,
                'currency': 'usd',
                'billing_interval': 'month',
                'features': 'Up to 5 projects, Basic support, 1 GB storage',
                'is_active': True,
            },
            {
                'name': 'Professional',
                'description': 'For growing teams',
                'stripe_price_id': 'price_professional_monthly',
                'stripe_product_id': 'prod_professional',
                'price': 29.99,
                'currency': 'usd',
                'billing_interval': 'month',
                'features': 'Unlimited projects, Priority support, 100 GB storage, Advanced analytics',
                'is_active': True,
            },
            {
                'name': 'Enterprise',
                'description': 'For large organizations',
                'stripe_price_id': 'price_enterprise_monthly',
                'stripe_product_id': 'prod_enterprise',
                'price': 99.99,
                'currency': 'usd',
                'billing_interval': 'month',
                'features': 'Unlimited everything, Dedicated support, 1 TB storage, Custom integrations, SSO',
                'is_active': True,
            },
        ]

        for plan_data in plans_data:
            plan, created = Plan.objects.get_or_create(
                stripe_price_id=plan_data['stripe_price_id'],
                defaults=plan_data
            )
            
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Created plan: {plan.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'~ Plan already exists: {plan.name}')
                )
