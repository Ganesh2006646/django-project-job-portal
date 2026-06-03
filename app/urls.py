from django.urls import path

from . import views

urlpatterns = [
	# ── Public Pages ──
	path('', views.index, name='index'),
	path('about/', views.about, name='about'),
	path('contact/', views.contact, name='contact'),

	# ── Authentication ──
	path('signup/', views.signup, name='signup'),
	path('signin/', views.signin, name='signin'),
	path('verify-otp/', views.verify_otp, name='verify_otp'),
	path('signout/', views.signout, name='signout'),

	# ── Candidate ──
	path('candidate/jobs/', views.candidate_jobs, name='candidate_jobs'),
	path('candidate/jobs/<int:job_id>/', views.candidate_job_detail, name='candidate_job_detail'),
	path('candidate/jobs/<int:job_id>/apply/', views.candidate_job_apply, name='candidate_job_apply'),
	path('candidate/profile/', views.profile_detail, name='profile_detail'),
	path('candidate/profile/edit/', views.profile_edit, name='profile_edit'),
	path('candidate/profile/delete/', views.profile_delete, name='profile_delete'),

	# ── Company ──
	path('company/dashboard/', views.company_dashboard, name='company_dashboard'),
	path('company/profile/edit/', views.company_profile_edit, name='company_profile_edit'),
	path('company/jobs/', views.company_job_list, name='company_job_list'),
	path('company/jobs/post/', views.company_job_form, name='company_job_create'),
	path('company/jobs/<int:job_id>/edit/', views.company_job_form, name='company_job_edit'),
	path('company/jobs/<int:job_id>/delete/', views.company_job_delete, name='company_job_delete'),
	path('company/applicants/', views.company_applicants, name='company_applicants'),

	# ── Admin Portal ──
	path('admin-portal/login/', views.admin_login, name='admin_login'),
	path('admin-portal/logout/', views.admin_logout, name='admin_logout'),
	path('admin-portal/dashboard/', views.admin_dashboard, name='admin_dashboard'),
	path('admin-portal/candidates/', views.admin_candidates, name='admin_candidates'),
	path('admin-portal/companies/', views.admin_companies, name='admin_companies'),
	path('admin-portal/jobs/', views.admin_jobs, name='admin_jobs'),
	path('admin-portal/jobs/<int:job_id>/delete/', views.admin_delete_job, name='admin_delete_job'),
	path('admin-portal/applications/', views.admin_applications, name='admin_applications'),
	path('admin-portal/applications/<int:app_id>/delete/', views.admin_delete_application, name='admin_delete_application'),
	path('admin-portal/users/<int:user_id>/toggle-verify/', views.admin_toggle_verification, name='admin_toggle_verification'),
	path('admin-portal/users/<int:user_id>/delete/', views.admin_delete_user, name='admin_delete_user'),
]
