# Stripe Integration Guide

This document explains how to set up Stripe billing for your Django SaaS application.

## Overview

The SaaS project now includes Stripe integration for subscription billing with the following features:

- ✅ Multiple subscription plans (Starter, Professional, Enterprise)
- ✅ Automatic customer creation on Stripe
- ✅ Subscription management (create, cancel)
- ✅ Webhook handlers for payment events
- ✅ Tenant billing page with plan selection
- ✅ Admin dashboard for plan and subscription management

## Step 1: Set Up Your Stripe Account

1. **Sign up at [stripe.com](https://stripe.com)**
2. **Get API Keys:**
   - Go to Dashboard → Developers → API Keys
   - Copy your **Publishable Key** (starts with `pk_`)
   - Copy your **Secret Key** (starts with `sk_`)
   - These should be test keys for development

## Step 2: Configure Stripe Keys

Update `saas_project/.env` with your real Stripe keys:

```env
STRIPE_PUBLISHABLE_KEY=pk_test_your_publishable_key_here
STRIPE_SECRET_KEY=sk_test_your_secret_key_here
STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret_here
```

## Step 3: Create Sample Plans

Run the management command to populate sample plans in your database:

```bash
python manage.py create_plans
```

This creates three plans:
- **Starter**: $9.99/month - Up to 5 projects
- **Professional**: $29.99/month - Unlimited projects
- **Enterprise**: $99.99/month - Full features

## Step 4: Configure Plans in Stripe Dashboard

1. **In Stripe Dashboard:**
   - Go to Products → Create a product
   - Add pricing tiers that match your plans
   - Copy the Price IDs (starts with `price_`)

2. **Update Plans in Django Admin:**
   - Go to `/admin/core/plan/`
   - Edit each plan and update `stripe_price_id` with the real Stripe Price ID

## Step 5: Set Up Webhooks

Webhooks allow Stripe to notify your app of payment events.

### Local Testing (ngrok)

1. **Download and run ngrok:**
   ```bash
   ngrok http 8000
   ```

2. **Get your public URL** (e.g., `https://abc123.ngrok.io`)

3. **In Stripe Dashboard:**
   - Go to Developers → Webhooks → Add endpoint
   - URL: `https://your-ngrok-url.ngrok.io/webhooks/stripe/`
   - Events: Select:
     - `invoice.payment_succeeded`
     - `customer.subscription.updated`
     - `customer.subscription.deleted`
   - Copy the Webhook Secret and update `.env`:
     ```env
     STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret
     ```

### Production Setup

When deploying to production:

1. Replace ngrok URL with your actual domain
2. Use production API keys (start with `pk_live_` and `sk_live_`)
3. Set webhook endpoint to `https://yourdomain.com/webhooks/stripe/`

## Step 6: Test the Integration

1. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

2. **Register a test account:**
   - Navigate to `/register/`
   - Create an account

3. **Visit the billing page:**
   - Navigate to `/billing/`
   - You should see the available plans

4. **Subscribe to a plan:**
   - Click "Subscribe Now" on any plan
   - In development, subscriptions are created without requiring payment

## Models and Database Schema

### Plan Model

```python
class Plan(models.Model):
    name: str              # Plan name (e.g., "Professional")
    description: str       # Plan description
    stripe_price_id: str   # Stripe Price ID
    stripe_product_id: str # Stripe Product ID
    price: Decimal         # Price in USD
    currency: str          # Currency (default: 'usd')
    billing_interval: str  # 'month' or 'year'
    features: str          # Comma-separated features
    is_active: bool        # Whether plan is available
```

### Subscription Model

```python
class Subscription(models.Model):
    tenant: Tenant         # The tenant/company
    plan: Plan             # The subscribed plan
    stripe_subscription_id: str  # Stripe Subscription ID
    status: str            # 'active', 'canceled', 'past_due', etc.
    current_period_start: DateTime
    current_period_end: DateTime
```

### Updated Tenant Model

```python
class Tenant(models.Model):
    stripe_customer_id: str  # Stripe Customer ID
    # ... other fields
```

## API Endpoints

### Billing Routes

- **GET `/billing/`** - Display billing page with plans
- **POST `/subscribe/<plan_id>/`** - Subscribe to a plan
- **POST `/cancel-subscription/`** - Cancel active subscription
- **POST `/webhooks/stripe/`** - Stripe webhook handler

## Views and Functions

### `core/billing.py`

- `billing_page()` - Display available plans and current subscription
- `create_stripe_customer()` - Create Stripe customer for tenant
- `subscribe_to_plan()` - Handle subscription creation
- `cancel_subscription()` - Cancel active subscription
- `stripe_webhook()` - Handle Stripe webhook events

## Admin Interface

New admin pages for managing:

- **Plans** - Create and manage subscription plans
- **Subscriptions** - View all tenant subscriptions and their status
- **Tenants** - View Stripe customer IDs
- **Users** - Manage users with role assignments

## Webhook Events Handled

1. **`invoice.payment_succeeded`** - Mark subscription as active
2. **`customer.subscription.updated`** - Update subscription status
3. **`customer.subscription.deleted`** - Mark subscription as canceled

## Testing with Stripe

### Test Card Numbers

Use these card numbers in the Stripe test environment:

| Card | Number | Status |
|------|--------|--------|
| Visa | 4242 4242 4242 4242 | Successful |
| Visa | 4000 0000 0000 0002 | Card declined |
| American Express | 3782 822463 10005 | Successful |
| Mastercard | 5555 5555 5555 4444 | Successful |

**All test cards:**
- Use any future expiry date
- Use any 3-digit CVC

## Important Notes

### Development

- Use Stripe **test mode** keys (pk_test_, sk_test_)
- Test cards won't charge real money
- Webhooks can be tested with ngrok
- Perfect for development and testing

### Production Checklist

- [ ] Switch to **live mode** keys (pk_live_, sk_live_)
- [ ] Update STRIPE_WEBHOOK_SECRET with production value
- [ ] Update webhook endpoint URL in Stripe Dashboard
- [ ] Enable HTTPS (required by Stripe)
- [ ] Set DEBUG = False in Django
- [ ] Use environment variables for all sensitive keys
- [ ] Test full payment flow with real test transactions
- [ ] Monitor Stripe Dashboard for errors

## Troubleshooting

### Webhook Not Triggering

1. Check ngrok is running: `ngrok http 8000`
2. Verify webhook URL in Stripe Dashboard matches ngrok URL
3. Check Django logs for errors
4. Verify STRIPE_WEBHOOK_SECRET is correct

### Subscription Not Creating

1. Verify Stripe API keys are correct in .env
2. Check customer was created in Stripe Dashboard
3. Verify plan's stripe_price_id is correct
4. Check Django logs for error messages

### Cards Being Declined

1. Use valid test card numbers (see table above)
2. Ensure expiry date is in the future
3. Use any 3-digit CVC for test cards

## Next Steps

1. **Complete Payment Integration:**
   - Implement Stripe Elements for card collection
   - Handle 3D Secure authentication

2. **Add Invoices:**
   - Create invoice models and tracking
   - Email invoices to tenants

3. **Usage-Based Billing:**
   - Track feature usage
   - Implement metered billing

4. **Upgrade/Downgrade:**
   - Allow plan changes mid-cycle
   - Proration calculations

## References

- [Stripe Python SDK](https://stripe.com/docs/stripe-sdks/python)
- [Django Stripe Integration](https://stripe.com/docs/stripe-sdks/django)
- [Stripe API Documentation](https://stripe.com/docs/api)
- [Webhook Signing](https://stripe.com/docs/webhooks/signatures)
