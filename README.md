# Polo Cabs - Django Web Application Project

> **Academic Submission & Technical Documentation**  
> **Theme:** Simple, Fast & Affordable City Cab Booking Platform (Polo)

---

## 1. Project Title
**Polo Cabs - Simple, Fast & Affordable City Mobility**

## 2. Student & Submission Details
- **Student Name:** Nikhil Singh
- **Course / Degree:** Web Application Development / Software Engineering
- **Roll Number:** *[Your Roll Number]*
- **Section / Batch:** *[Your Section]*
- **Date of Submission:** November 2026

---

## 3. Project Objective
The objective of this project is to build a streamlined, clean, and reliable multi-page web application in **Django** called **Polo**. The application is focused, minimalist, and directly addresses all academic requirements:
1. Multi-page architecture built using Django template inheritance (`base.html`), views, and URL routing.
2. Three connected content pages:
   - **Home Page** (`/`): Landing page with hero banner, quick fare estimator, popular Polo rides, and key features.
   - **Content Page A - Rides & Services** (`/services/`): Complete listing of Polo cab categories with transparent pricing and a comparison table.
   - **Content Page B - Ride Details & Fare Calculator** (`/services/<slug>/`): Dedicated page for each ride type with dynamic distance slider fare calculator and direct booking form.
   - **Content Page C - About Us** (`/about/`): Information about Polo, core values, safety standards, and contact details.
3. **Login** (`/login/`) and **Sign Up** (`/signup/`) authentication pages with server-side validation, password matching, CSRF protection, and secure PBKDF2 password hashing.
4. Dedicated **Book a Cab** page (`/book/`) with live fare estimation and instant booking confirmation.
5. Consistent header and footer across all pages with zero broken links.

---

## 4. Website Theme & Design
- **Theme:** Clean, modern city cab booking platform (**Polo**).
- **Aesthetic:** Minimalist and modern palette with dark slate (`#0F172A`), fresh emerald green (`#10B981`), crisp cards, clear typography (*Plus Jakarta Sans*), and responsive layouts.
- **Philosophy:** Simple, uncluttered, intuitive, and easy to navigate.

---

## 5. Mandatory & Connected Pages

| # | Page Name | URL Route | Description & Key Features |
|---|-----------|-----------|----------------------------|
| **1** | **Home Page** | `/` | Default landing page. Features hero banner, quick fare estimate card, cards for Polo Mini, Sedan, SUV, Auto, and Bike, 3 core value cards, and clean call-to-action. |
| **2** | **Rides & Services** *(Content Page A)* | `/services/` | Browse all Polo ride options with base fare, per-km rate, passenger capacity, quick comparison table, and direct buttons to *View Details* and *Book Now*. |
| **3** | **Ride Details & Calculator** *(Content Page B)* | `/services/<slug>/` | In-depth view for a selected cab type (e.g. `polo-sedan`, `polo-mini`). Features an **interactive dynamic distance slider** calculating total trip cost, direct booking form, and other ride links. |
| **4** | **About Us** *(Content Page C)* | `/about/` | Explains Polo's mission, core commitments (affordable fares, verified drivers, clean fleet), helpline, and contact email. |
| **5** | **Book a Cab** | `/book/` | Dedicated booking page with pre-population support, passenger details, pickup/drop inputs, distance calculation, and instant booking confirmation. |
| **6** | **Login Page** | `/login/` | Username and password form with validation, error feedback, links to Sign Up and Return to Home. |
| **7** | **Sign Up Page** | `/signup/` | Full name, username, email, password, and confirm password. Checks matching passwords, min length, uniqueness, and hashes passwords securely using Django's PBKDF2/SHA-256 (`create_user`). Links to Login and Return to Home. |
| **8** | **Logout** | `/logout/` | Safely logs out user session with a confirmation message and redirect. |

---

## 6. Navigation Flow

```
                         [ HOME PAGE (/) ]
                 (Hero Banner & Quick Fare Estimate)
                             │
     ┌───────────────────────┼──────────────────────────┐
     ▼                       ▼                          ▼
[ Our Rides ]      [ Ride Details & Calc ]        [ About Us ]
 (/services/)        (/services/<slug>/)            (/about/)
     │                       │                          │
     └───────────┬───────────┴──────────────────────────┘
                 ▼
          [ Book a Cab ]  ──► (Booking Confirmed) ──► [ Home Page ]
             (/book/)
                 ▲
                 │
┌────────────────┴────────────────┐
▼                                 ▼
[ Login ]  ◄── (Switch / Links) ──►  [ Sign Up ]
(/login/)                             (/signup/)
│                                     │
└──────────► Return to Home ◄─────────┘
```

---

## 7. Technologies Used
- **Backend Framework:** Python 3.14 + Django 6.1
- **Database:** SQLite3 (Django ORM with `RideCategory`, `Booking`, and Django's built-in `User` model)
- **Frontend / Templates:** Django Template Language (DTL), HTML5 semantic markup
- **Styling:** Custom Vanilla CSS3 (clean, minimal, responsive Flexbox and CSS Grid)
- **Icons & Fonts:** Font Awesome 6.5.1, Google Fonts (*Plus Jakarta Sans*)
- **Client Scripting:** Lightweight Vanilla JavaScript for mobile menu toggle and real-time fare sliders
- **Security:** Django CSRF Protection (`{% csrf_token %}`), PBKDF2 Password Hashing, Server-Side Form Validation

---

## 8. Project Structure
```
Django_project/
├── manage.py
├── db.sqlite3
├── README.md
├── ola_cabs/                          # Core Django Project Configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── rides/                             # Polo Rides Application
    ├── admin.py                       # Admin models registration
    ├── forms.py                       # SignUpForm, LoginForm, BookingForm
    ├── models.py                      # RideCategory, Booking
    ├── tests.py                       # Automated test suite (7 tests)
    ├── urls.py                        # Clean app routes
    ├── views.py                       # Views for pages and auth workflows
    ├── management/
    │   └── commands/
    │       └── seed_rides.py          # Seeds 5 Polo ride categories
    ├── static/
    │   └── rides/
    │       ├── css/style.css          # Clean Polo stylesheet
    │       └── js/main.js             # Interactive client scripts
    └── templates/
        └── rides/
            ├── base.html              # Shared header, navigation & footer
            ├── home.html              # Landing page
            ├── services.html          # Content Page A: Rides Catalog
            ├── ride_detail.html       # Content Page B: Ride Details & Calculator
            ├── about.html             # Content Page C: About Us
            ├── book.html              # Book a Cab page
            ├── login.html             # Login page
            └── signup.html            # Sign Up page
```

---

## 9. How to Run the Project Locally

### Step 1: Open Terminal in Project Directory
```bash
cd /Users/nikhilsingh/Django_project
```

### Step 2: Apply Migrations and Seed Polo Categories
```bash
python3 manage.py migrate
python3 manage.py seed_rides
```
*(Populates Polo Mini, Polo Sedan, Polo SUV, Polo Auto, and Polo Bike).*

### Step 3: Run Automated Tests
```bash
python3 manage.py test
```
*7/7 unit tests will pass successfully.*

### Step 4: Start the Django Development Server
```bash
python3 manage.py runserver
```

### Step 5: Open in Your Browser
- **Home:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Rides & Services:** [http://127.0.0.1:8000/services/](http://127.0.0.1:8000/services/)
- **Ride Details (Polo Sedan):** [http://127.0.0.1:8000/services/polo-sedan/](http://127.0.0.1:8000/services/polo-sedan/)
- **About Us:** [http://127.0.0.1:8000/about/](http://127.0.0.1:8000/about/)
- **Book a Cab:** [http://127.0.0.1:8000/book/](http://127.0.0.1:8000/book/)
- **Login:** [http://127.0.0.1:8000/login/](http://127.0.0.1:8000/login/)
- **Sign Up:** [http://127.0.0.1:8000/signup/](http://127.0.0.1:8000/signup/)
# Django_App
