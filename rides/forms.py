from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import Booking, RideCategory


class SignUpForm(forms.Form):
    full_name = forms.CharField(
        max_length=120,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your full name',
            'autocomplete': 'name',
        }),
        label="Full Name"
    )
    username = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Choose a username',
            'autocomplete': 'username',
        }),
        label="Username"
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'name@example.com',
            'autocomplete': 'email',
        }),
        label="Email Address"
    )
    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter password (min. 6 characters)',
            'autocomplete': 'new-password',
        }),
        label="Password"
    )
    confirm_password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Confirm your password',
            'autocomplete': 'new-password',
        }),
        label="Confirm Password"
    )

    def clean_username(self):
        username = self.cleaned_data.get('username', '').strip()
        if not username:
            raise ValidationError("Username is required.")
        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError("This username is already taken. Please choose another.")
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip().lower()
        if not email:
            raise ValidationError("Email is required.")
        if User.objects.filter(email__iexact=email).exists():
            raise ValidationError("An account with this email already exists.")
        return email

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if len(password) < 6:
            raise ValidationError("Password must be at least 6 characters long.")
        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match. Please re-enter carefully.")

        return cleaned_data


class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter username',
            'autocomplete': 'username',
        }),
        label="Username"
    )
    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter password',
            'autocomplete': 'current-password',
        }),
        label="Password"
    )


class BookingForm(forms.ModelForm):
    ride_category = forms.ModelChoiceField(
        queryset=RideCategory.objects.all(),
        empty_label="Choose cab type",
        widget=forms.Select(attrs={'class': 'form-input', 'id': 'bookingRideCategory'}),
        label="Ride Type"
    )

    class Meta:
        model = Booking
        fields = [
            'passenger_name',
            'passenger_phone',
            'ride_category',
            'pickup_location',
            'drop_location',
            'distance_km',
        ]
        widgets = {
            'passenger_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Your Full Name'}),
            'passenger_phone': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Phone Number (e.g. 9876543210)'}),
            'pickup_location': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Pickup Location'}),
            'drop_location': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Drop Location'}),
            'distance_km': forms.NumberInput(attrs={'class': 'form-input', 'min': '1', 'max': '100', 'step': '0.5', 'id': 'bookingDistanceInput'}),
        }
