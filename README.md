# Django Project - Job Portal

## Introduction to Django
Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design. It is used to build robust web applications quickly, offering features like an ORM (Object-Relational Mapping), built-in authentication, and an admin panel. Django is widely used in various applications such as content management systems, e-commerce sites, and social networks due to its scalability and security.

## Installation & Setup
To install Django and set up the project:
```bash
pip install django
pip install mysqlclient  # For MySQL database connection
pip install Pillow       # For image uploading
```
Commands for database connections and migrations:
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Features
* **Authentication**: Login, Register, OTP Verification
* **Job Management**: Post a job, Apply for a job, Job Listings
* **Admin Dashboard**: Manage users and companies, perform CRUD operations
* **Company Dashboard**: Manage job postings and applications
* **Candidate Dashboard**: View and apply for jobs

## Architecture & Modules
This project follows the **MVT (Model-View-Template)** architecture:
* **Models**: Define the database schema and handle data logic.
* **Views**: Handle business logic and process user requests.
* **Templates**: Handle the presentation layer using Jinja/Django templating language and Bootstrap.

### Key Modules:
* **User Authentication**: Managing sessions, login, and registration.
* **Company Management**: Job creation, tracking applicants.
* **Admin Management**: Managing all system data, verifying companies and users.

## Database Schema (Models)
* `UserMaster`: Core user model managing Candidates and Companies, including verification status.
* `Company`: Stores company details, linked to `UserMaster`.
* `Candidate`: Stores candidate details, linked to `UserMaster`.
* `Job`: Job postings linked to Companies.
* `Application`: Links Candidates to Jobs they have applied for.

## Technical Implementations
* **Bootstrap Templates**: Used for responsive and modern UI loading.
* **Forms & Data Handling**: Used `<form>` tags with appropriate action methods (`POST`/`GET`), CSRF tokens for security, and URL formatting for routing.
* **Database Updates**: Using Django ORM queries for CRUD operations.
* **Session Framework**: Managing user logins and role-based redirects.

## Demo Logins
**Admin Login:**
* Email: `admin@gmail.com`
* Password: `c1`

**Company Login (Demo):**
* Email: `company@gmail.com` (Example demo company)
* Password: `c1`

## My Learning & Takeaways
Building this project provided hands-on experience with:
* **Jinja / Django Templates**: Rendering dynamic data in HTML.
* **MVT Architecture**: Structuring a scalable web application.
* **Environment Setup**: Managing virtual environments and dependencies.
* **Database Connectivity**: Connecting to external databases (e.g., MySQL).
* **Migrations**: Managing database schema changes over time.
* **AJAX**: For asynchronous data loading and dynamic interactions.
* **Authentication & OTP**: Securing user access and verifying identities.
* **Bootstrap Templates**: Integrating third-party UI frameworks for responsive design.
* **ORM Queries**: Interacting with the database using Python objects instead of raw SQL.
* **Session Framework**: Maintaining user states and securely managing logins across requests.
