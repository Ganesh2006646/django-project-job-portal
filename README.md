<div align="center">

# 🚀 Django Project - Job Portal

![Django](https://img.shields.io/badge/django-%23092E20.svg?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![MySQL](https://img.shields.io/badge/mysql-%2300f.svg?style=for-the-badge&logo=mysql&logoColor=white)
![Bootstrap](https://img.shields.io/badge/bootstrap-%238511FA.svg?style=for-the-badge&logo=bootstrap&logoColor=white)

</div>

Welcome to the **Django Job Portal**, a full-featured web application that connects candidates with companies. Built using the **MVT (Model-View-Template)** architecture, this platform provides secure authentication, dedicated dashboards for companies and candidates, and a powerful admin portal to oversee everything.

---

## 🌟 Key Features

### 🔐 Authentication & Security
- **Role-Based Login**: Distinct login portals for Admins, Companies, and Candidates.
- **OTP Verification**: Secure email-based OTP verification during registration.
- **Session Management**: Secure user state maintenance across the application.

### 🏢 Company Portal
- **Job Management**: Effortlessly post, edit, and manage job listings.
- **Applicant Tracking**: Review candidate applications directly from the dashboard.

### 👨‍💻 Candidate Portal
- **Job Discovery**: Browse and apply for open job roles.
- **Application History**: Track the status of jobs applied for.

### 🛡️ Admin Dashboard
- **Centralized Control**: Manage all users (Companies and Candidates).
- **Verification System**: Approve or verify company accounts.
- **CRUD Operations**: Complete oversight over jobs, users, and applications.

---

## 🏗️ Architecture & Modules

This project follows Django's robust **MVT architecture**:
- **Models**: Defines the database schema and relational logic.
- **Views**: Handles core business logic and request processing.
- **Templates**: Renders the presentation layer using Django/Jinja templating and Bootstrap.

### 🗄️ Database Schema
- `UserMaster`: Core user model managing Candidates and Companies, tracking verification status.
- `Company`: Stores specific company details, linked to `UserMaster`.
- `Candidate`: Stores candidate profiles, linked to `UserMaster`.
- `Job`: Job postings, linked to specific Companies.
- `Application`: Tracks Candidates and the Jobs they've applied to.

---

## 🛠️ Technical Implementations

- **Frontend**: Responsive and modern UI powered by **Bootstrap**.
- **Data Handling**: Secure `<form>` tags utilizing `POST`/`GET` methods, with CSRF tokens for maximum security.
- **Database**: Django ORM for seamless, object-oriented database interactions.
- **Dynamic Content**: Asynchronous data loading and interactive elements using AJAX.

---

## 🚀 Installation & Setup

Want to run this locally? Follow these steps:

1. **Install Dependencies:**
   ```bash
   pip install django
   pip install mysqlclient  # For MySQL database connection
   pip install Pillow       # For image uploading
   ```

2. **Database Setup & Migrations:**
   Ensure your MySQL server is running and configured in `settings.py`, then run:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Run the Server:**
   ```bash
   python manage.py runserver
   ```
   *The app will be available at `http://127.0.0.1:8000/`*

---

## 🔑 Demo Logins

Use the following credentials to explore the different portals:

| Role | Portal URL | Email | Password |
| :--- | :--- | :--- | :--- |
| **🛡️ Admin** | `/admin-portal/login/` | `admin@gmail.com` | `admin123` |
| **🏢 Company** | `/signin/` | `company@gmail.com` | `company123` |
| **👨‍💻 Candidate** | `/signin/` | `c1@gmail.com` | `c1231` |

---

## 📚 My Learning & Takeaways

Building this project was a fantastic journey into full-stack development with Django. Key learnings include:
- **Jinja / Django Templates**: Mastering dynamic data rendering within HTML.
- **MVT Architecture**: Structuring a scalable and maintainable web application.
- **Environment Setup**: Managing dependencies and virtual environments.
- **Database Connectivity**: Integrating external databases like MySQL seamlessly.
- **Migrations**: Evolving the database schema over time without data loss.
- **AJAX**: Implementing asynchronous interactions for a smoother user experience.
- **Authentication**: Building secure, role-based access control and OTP workflows.
- **ORM Queries**: Leveraging Python objects for database CRUD operations instead of raw SQL.

---

## 🔮 Future Improvements

- Add advanced filtering for job searches (e.g., by location, salary, experience).
- Implement an in-app messaging system between candidates and companies.
- Enhance the UI with more interactive features and animations.
- Add email notifications for application status updates.

---

**Developed with ❤️ by Ganesh**
