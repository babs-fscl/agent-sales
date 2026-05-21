from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .models import User, Tenant


def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard_home')
        
    if request.method == 'POST':
        tenant_name = request.POST.get('tenant_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        plan = request.POST.get('plan', 'free')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        # Create Tenant
        tenant = Tenant.objects.create(name=tenant_name, subscription_plan=plan)

        # Create User
        user = User.objects.create_user(username=username, email=email, password=password, tenant=tenant)

        login(request, user)
        messages.success(request, 'Registration successful! Welcome to DataPilot.')

        if plan != 'free':
            return redirect('paystack_checkout')
        return redirect('dashboard_home')

    return render(request, 'tenants/register.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard_home')
        
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard_home')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'tenants/login.html')


def logout_view(request):
    logout(request)
    return redirect('landing_home')


def paystack_checkout(request):
    # Mock Paystack checkout page
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        # Simulate successful payment
        tenant = request.user.tenant
        tenant.is_active_subscription = True
        tenant.save()
        messages.success(request, 'Payment successful! Subscription active.')
        return redirect('dashboard_home')

    return render(request, 'tenants/paystack_checkout.html')
