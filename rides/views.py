from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import RideCategory, Booking
from .forms import SignUpForm, LoginForm, BookingForm


def home(request):
    categories = RideCategory.objects.all()
    return render(request, 'rides/home.html', {
        'categories': categories,
        'title': 'Polo - Simple, Fast & Affordable Cabs',
    })


def services_list(request):
    categories = RideCategory.objects.all()
    return render(request, 'rides/services.html', {
        'categories': categories,
        'title': 'Polo Rides & Services - Choose Your Ride',
    })


def ride_detail(request, slug):
    category = get_object_or_404(RideCategory, slug=slug)
    other_categories = RideCategory.objects.exclude(id=category.id)[:3]

    initial_data = {
        'ride_category': category,
        'distance_km': 6.0,
    }
    if request.user.is_authenticated:
        initial_data['passenger_name'] = request.user.get_full_name() or request.user.username

    form = BookingForm(initial=initial_data)

    return render(request, 'rides/ride_detail.html', {
        'category': category,
        'other_categories': other_categories,
        'form': form,
        'title': f"{category.name} - Ride Details | Polo",
    })


def about(request):
    return render(request, 'rides/about.html', {
        'title': 'About Polo - Clean & Reliable City Transit',
    })


def book_ride(request):
    categories = RideCategory.objects.all()

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            if request.user.is_authenticated:
                booking.user = request.user

            dist = form.cleaned_data.get('distance_km') or Decimal('5.0')
            ride_cat = form.cleaned_data.get('ride_category')
            booking.fare = ride_cat.estimate_fare(dist)
            booking.save()

            messages.success(
                request,
                f"Booking confirmed for {booking.passenger_name}! Your {booking.ride_category.name} will arrive shortly. Estimated Fare: ₹{booking.fare}."
            )
            return redirect('home')
        else:
            messages.error(request, "Please check the form and fill in all required fields.")
    else:
        ride_slug = request.GET.get('ride')
        initial_data = {'distance_km': 5.0}

        if ride_slug:
            try:
                selected_cat = RideCategory.objects.get(slug=ride_slug)
                initial_data['ride_category'] = selected_cat
            except RideCategory.DoesNotExist:
                pass

        if request.user.is_authenticated:
            initial_data['passenger_name'] = request.user.get_full_name() or request.user.username

        form = BookingForm(initial=initial_data)

    return render(request, 'rides/book.html', {
        'form': form,
        'categories': categories,
        'title': 'Book a Ride | Polo',
    })


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            full_name = form.cleaned_data['full_name'].strip()
            username = form.cleaned_data['username'].strip()
            email = form.cleaned_data['email'].strip().lower()
            password = form.cleaned_data['password']

            name_parts = full_name.split(' ', 1)
            first_name = name_parts[0]
            last_name = name_parts[1] if len(name_parts) > 1 else ''

            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )

            login(request, user)
            messages.success(request, f"Welcome to Polo, {user.first_name or user.username}! Your account is ready.")
            return redirect('home')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = SignUpForm()

    return render(request, 'rides/signup.html', {
        'form': form,
        'title': 'Create Account | Polo',
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username'].strip()
            password = form.cleaned_data['password']

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome back, {user.first_name or user.username}!")
                return redirect('home')
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Please enter both username and password.")
    else:
        form = LoginForm()

    return render(request, 'rides/login.html', {
        'form': form,
        'title': 'Sign In | Polo',
    })


def logout_view(request):
    if request.user.is_authenticated:
        logout(request)
        messages.info(request, "You have been logged out.")
    return redirect('home')
