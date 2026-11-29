from decimal import Decimal
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from rides.models import RideCategory, Booking


class PoloAppTests(TestCase):
    def setUp(self):
        self.client = Client()

        self.mini = RideCategory.objects.create(
            name='Polo Mini',
            slug='polo-mini',
            vehicle_type='Hatchback',
            subtitle='Affordable everyday AC hatchbacks',
            description='Compact, comfortable rides for daily city commutes.',
            capacity=4,
            base_fare=Decimal('50.00'),
            per_km_rate=Decimal('12.00'),
            icon_name='car',
        )
        self.sedan = RideCategory.objects.create(
            name='Polo Sedan',
            slug='polo-sedan',
            vehicle_type='Sedan',
            subtitle='Spacious sedans with top-rated drivers',
            description='Enjoy extra legroom and smooth ride comfort.',
            capacity=4,
            base_fare=Decimal('80.00'),
            per_km_rate=Decimal('16.00'),
            icon_name='car-side',
        )

        self.user = User.objects.create_user(
            username='testuser',
            email='user@example.com',
            password='securePassword123',
            first_name='Aarav'
        )

    def test_home_page(self):
        """Home page opens at root URL, renders Polo branding, header, and footer."""
        res = self.client.get(reverse('home'))
        self.assertEqual(res.status_code, 200)
        self.assertTemplateUsed(res, 'rides/home.html')
        self.assertTemplateUsed(res, 'rides/base.html')
        self.assertContains(res, 'Polo')
        self.assertContains(res, 'Polo Mini')
        self.assertContains(res, 'Quick Fare Estimate')

    def test_services_page_content_page_a(self):
        """Content Page A (Services/Rides) lists Polo categories."""
        res = self.client.get(reverse('services'))
        self.assertEqual(res.status_code, 200)
        self.assertTemplateUsed(res, 'rides/services.html')
        self.assertContains(res, 'Polo Rides & Services')
        self.assertContains(res, 'Polo Mini')
        self.assertContains(res, 'Polo Sedan')

    def test_ride_detail_content_page_b(self):
        """Content Page B (Ride Details) displays individual ride details & fare calculator."""
        res = self.client.get(reverse('ride_detail', kwargs={'slug': 'polo-sedan'}))
        self.assertEqual(res.status_code, 200)
        self.assertTemplateUsed(res, 'rides/ride_detail.html')
        self.assertContains(res, 'Polo Sedan')
        self.assertContains(res, 'Fare Calculator')

    def test_about_page_content_page_c(self):
        """Content Page C (About Us) explains Polo and its mission."""
        res = self.client.get(reverse('about'))
        self.assertEqual(res.status_code, 200)
        self.assertTemplateUsed(res, 'rides/about.html')
        self.assertContains(res, 'About Polo Cabs')
        self.assertContains(res, 'Affordable Fares')

    def test_book_ride_get_and_post(self):
        """Booking page GET and POST creates booking and calculates fare."""
        res_get = self.client.get(reverse('book_ride'))
        self.assertEqual(res_get.status_code, 200)

        post_data = {
            'passenger_name': 'Karan Mehta',
            'passenger_phone': '9876543210',
            'ride_category': self.mini.id,
            'pickup_location': 'Station Road',
            'drop_location': 'City Mall',
            'distance_km': '5.0',
        }
        res_post = self.client.post(reverse('book_ride'), post_data, follow=True)
        self.assertEqual(res_post.status_code, 200)
        self.assertTrue(Booking.objects.filter(passenger_name='Karan Mehta').exists())

        booking = Booking.objects.get(passenger_name='Karan Mehta')
        # Base 50 + (5 * 12) = 110.00
        self.assertEqual(booking.fare, Decimal('110.00'))

    def test_signup_validation_and_registration(self):
        """Sign up validates matching passwords and creates user with hashed password."""
        # Password mismatch
        bad_data = {
            'full_name': 'Neha Gupta',
            'username': 'nehagupta',
            'email': 'neha@example.com',
            'password': 'password123',
            'confirm_password': 'wrongpassword',
        }
        res_bad = self.client.post(reverse('signup'), bad_data)
        self.assertFormError(res_bad.context['form'], 'confirm_password', 'Passwords do not match. Please re-enter carefully.')

        # Successful registration
        good_data = {
            'full_name': 'Neha Gupta',
            'username': 'nehagupta',
            'email': 'neha@example.com',
            'password': 'validPassword123',
            'confirm_password': 'validPassword123',
        }
        res_good = self.client.post(reverse('signup'), good_data, follow=True)
        self.assertEqual(res_good.status_code, 200)
        self.assertTrue(User.objects.filter(username='nehagupta').exists())

        user = User.objects.get(username='nehagupta')
        self.assertNotEqual(user.password, 'validPassword123')
        self.assertTrue(user.check_password('validPassword123'))

    def test_login_and_logout(self):
        """User login and logout flow."""
        # Invalid login
        res_bad = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'wrongpassword'
        })
        self.assertContains(res_bad, 'Invalid username or password')

        # Valid login
        res_good = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'securePassword123'
        }, follow=True)
        self.assertEqual(res_good.status_code, 200)
        self.assertContains(res_good, 'Hi, Aarav')

        # Logout
        res_logout = self.client.get(reverse('logout'), follow=True)
        self.assertEqual(res_logout.status_code, 200)
        self.assertContains(res_logout, 'You have been logged out.')
