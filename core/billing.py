import stripe
from django.conf import settings
from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required

from core.models import Plan, Subscription, Tenant

# Initialize Stripe
stripe.api_key = settings.STRIPE_SECRET_KEY


@login_required
def billing_page(request):
    """Display billing page with available plans"""
    plans = Plan.objects.filter(is_active=True)
    subscription = None
    
    # Check if user has a tenant
    if request.user.tenant:
        try:
            subscription = request.user.tenant.subscription
        except Subscription.DoesNotExist:
            subscription = None
    else:
        # Redirect to project/home if no tenant
        return redirect('home')
    
    context = {
        'plans': plans,
        'current_subscription': subscription,
        'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY,
    }
    return render(request, 'billing.html', context)


def create_stripe_customer(tenant):
    """Create a Stripe customer for a tenant"""
    if tenant.stripe_customer_id:
        return tenant.stripe_customer_id
    
    customer = stripe.Customer.create(
        name=tenant.name,
        email=f"billing@{tenant.domain}",
        description=f"SaaS Tenant: {tenant.name}",
    )
    tenant.stripe_customer_id = customer['id']
    tenant.save()
    return customer['id']


@login_required
@require_http_methods(["POST"])
def subscribe_to_plan(request, plan_id):
    """Create a subscription for the tenant"""
    try:
        plan = Plan.objects.get(id=plan_id)
        tenant = request.user.tenant
        
        if not tenant:
            return JsonResponse({'error': 'No tenant associated with user'}, status=400)
        
        # Create Stripe customer if needed
        customer_id = create_stripe_customer(tenant)
        
        # Create subscription
        subscription = stripe.Subscription.create(
            customer=customer_id,
            items=[{'price': plan.stripe_price_id}],
            payment_behavior='default_incomplete',
            expand=['latest_invoice.payment_intent'],
        )
        
        # Save subscription to database
        tenant_subscription, created = Subscription.objects.get_or_create(
            tenant=tenant,
            defaults={
                'plan': plan,
                'stripe_subscription_id': subscription['id'],
                'status': subscription['status'],
            }
        )
        
        if not created:
            tenant_subscription.plan = plan
            tenant_subscription.stripe_subscription_id = subscription['id']
            tenant_subscription.status = subscription['status']
            tenant_subscription.save()
        
        # Return client secret for payment confirmation
        latest_invoice = subscription['latest_invoice']
        if latest_invoice and 'payment_intent' in latest_invoice:
            return JsonResponse({
                'status': 'success',
                'client_secret': latest_invoice['payment_intent']['client_secret'],
            })
        
        return JsonResponse({'status': 'success'})
    
    except Plan.DoesNotExist:
        return JsonResponse({'error': 'Plan not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@login_required
@require_http_methods(["POST"])
def cancel_subscription(request):
    """Cancel the tenant's subscription"""
    try:
        tenant = request.user.tenant
        
        if not tenant:
            return JsonResponse({'error': 'No tenant associated with user'}, status=400)
        
        subscription = Subscription.objects.get(tenant=tenant)
        
        # Cancel on Stripe
        stripe.Subscription.delete(subscription.stripe_subscription_id)
        
        # Update in database
        subscription.status = 'canceled'
        subscription.save()
        
        return JsonResponse({'status': 'success', 'message': 'Subscription canceled'})
    
    except Subscription.DoesNotExist:
        return JsonResponse({'error': 'No active subscription'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@csrf_exempt
@require_http_methods(["POST"])
def stripe_webhook(request):
    """Handle Stripe webhook events"""
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    endpoint_secret = settings.STRIPE_WEBHOOK_SECRET
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, endpoint_secret
        )
    except ValueError:
        return JsonResponse({'error': 'Invalid payload'}, status=400)
    except stripe.error.SignatureVerificationError:
        return JsonResponse({'error': 'Invalid signature'}, status=400)
    
    # Handle events
    if event['type'] == 'invoice.payment_succeeded':
        invoice = event['data']['object']
        subscription_id = invoice.get('subscription')
        
        if subscription_id:
            try:
                subscription = Subscription.objects.get(stripe_subscription_id=subscription_id)
                subscription.status = 'active'
                subscription.save()
            except Subscription.DoesNotExist:
                pass
    
    elif event['type'] == 'customer.subscription.updated':
        subscription_obj = event['data']['object']
        try:
            subscription = Subscription.objects.get(stripe_subscription_id=subscription_obj['id'])
            subscription.status = subscription_obj['status']
            subscription.current_period_start = subscription_obj['current_period_start']
            subscription.current_period_end = subscription_obj['current_period_end']
            subscription.save()
        except Subscription.DoesNotExist:
            pass
    
    elif event['type'] == 'customer.subscription.deleted':
        subscription_obj = event['data']['object']
        try:
            subscription = Subscription.objects.get(stripe_subscription_id=subscription_obj['id'])
            subscription.status = 'canceled'
            subscription.save()
        except Subscription.DoesNotExist:
            pass
    
    return JsonResponse({'status': 'success'}, status=200)
