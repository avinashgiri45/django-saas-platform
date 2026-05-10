"""
URL configuration for saas_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from core.views import (
    user_list, user_create, project_list, admin_dashboard,
    login_view, logout_view, register_view
)
from core.billing import billing_page, subscribe_to_plan, cancel_subscription, stripe_webhook

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", project_list, name="home"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("register/", register_view, name="register"),
    path("projects/", project_list, name="project_list"),
    path("users/", user_list, name="user_list"),
    path("users/create/", user_create, name="user_create"),
    path("admin-dashboard/", admin_dashboard, name="admin_dashboard"),
    path("billing/", billing_page, name="billing"),
    path("subscribe/<int:plan_id>/", subscribe_to_plan, name="subscribe"),
    path("cancel-subscription/", cancel_subscription, name="cancel_subscription"),
    path("webhooks/stripe/", stripe_webhook, name="stripe_webhook"),
]
