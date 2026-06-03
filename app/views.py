from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
import random

from .models import Candidate, Company, JobApplication, JobDetails, UserMaster


def get_profile_for_user(user):
	if user.role == 'candidate':
		return Candidate.objects.filter(user_id=user).first(), 'candidate'
	return Company.objects.filter(user_id=user).first(), 'company'


def get_session_user(request):
	user_id = request.session.get('user_id')
	if not user_id:
		return None
	return UserMaster.objects.filter(pk=user_id).first()


def require_company(request):
	user = get_session_user(request)
	if not user:
		return None, None, redirect('signin')
	if user.role != 'company':
		messages.error(request, 'This page is only available for company accounts.')
		return user, None, redirect('candidate_jobs')
	company = Company.objects.filter(user_id=user).first()
	if not company:
		return user, None, redirect('company_profile_edit')
	return user, company, None


def require_candidate(request):
	user = get_session_user(request)
	if not user:
		return None, redirect('signin')
	if user.role != 'candidate':
		messages.error(request, 'This page is only available for candidate accounts.')
		return user, redirect('company_dashboard')
	return user, None


# ── Public Pages ──

def index(request):
	jobs = JobDetails.objects.order_by('-is_created')[:4]
	return render(request, 'app/index.html', {'jobs': jobs})


def about(request):
	return render(request, 'app/about.html')


def contact(request):
	return render(request, 'app/contact.html')


# ── Auth ──

def signup(request):
	if request.method == 'POST':
		role = request.POST.get('role', '')
		email = request.POST.get('email', '').strip()
		password = request.POST.get('password', '')
		confirm_password = request.POST.get('confirm_password', '')
		otp = random.randint(100000, 999999)

		if role not in ['candidate', 'company']:
			messages.error(request, 'Please select candidate or company.')
			return render(request, 'app/signup.html')

		if UserMaster.objects.filter(email=email).exists():
			messages.error(request, 'User already exists with this email.')
			return render(request, 'app/signup.html')

		if password != confirm_password:
			messages.error(request, 'Password and confirm password do not match.')
			return render(request, 'app/signup.html')

		user = UserMaster.objects.create(
			email=email,
			password=password,
			otp=otp,
			role=role,
			is_verified=True,
		)

		messages.success(request, 'Account created successfully. Please sign in.')
		return redirect('signin')

	return render(request, 'app/signup.html')


def signin(request):
	if request.method == 'POST':
		email = request.POST.get('email', '').strip()
		password = request.POST.get('password', '')
		user = UserMaster.objects.filter(email=email, password=password).first()

		if not user:
			messages.error(request, 'Invalid email or password.')
		elif not user.is_verified:
			request.session['otp_email'] = user.email
			messages.error(request, 'Please verify OTP before sign in.')
			return redirect('verify_otp')
		else:
			request.session['user_id'] = user.pk
			request.session['user_role'] = user.role
			messages.success(request, 'Signed in successfully.')
			# Redirect based on role
			if user.role == 'company':
				return redirect('company_dashboard')
			else:
				return redirect('index')

	return render(request, 'app/signin.html')


def verify_otp(request):
	email = request.session.get('otp_email', '')

	if request.method == 'POST':
		email = request.POST.get('email', '').strip()
		otp = request.POST.get('otp', '').strip()
		user = UserMaster.objects.filter(email=email).first()

		if not user:
			messages.error(request, 'User not found.')
		elif str(user.otp) != otp:
			messages.error(request, 'OTP is not correct.')
		else:
			user.is_verified = True
			user.save()
			request.session.pop('otp_email', None)
			messages.success(request, 'OTP verified successfully.')
			return redirect('signin')

	return render(request, 'app/otp_verification.html', {'email': email})


def signout(request):
	request.session.flush()
	return render(request, 'app/signout.html')


# ── Candidate Profile ──

def profile_edit(request):
	user = get_session_user(request)
	if not user:
		return redirect('signin')

	# Company users should use the company profile edit
	if user.role == 'company':
		return redirect('company_profile_edit')

	if request.method == 'POST':
		profile_pic = request.FILES.get('profile_pic')
		candidate_data = {
			'firstname': request.POST.get('firstname', '').strip(),
			'lastname': request.POST.get('lastname', '').strip(),
			'contact': request.POST.get('contact', '').strip(),
			'state': request.POST.get('state', '').strip(),
			'city': request.POST.get('city', '').strip(),
			'address': request.POST.get('address', '').strip(),
			'dob': request.POST.get('dob', '').strip(),
			'gender': request.POST.get('gender', '').strip(),
		}
		if profile_pic:
			candidate_data['profile_pic'] = profile_pic

		Candidate.objects.update_or_create(
			user_id=user,
			defaults=candidate_data,
		)

		messages.success(request, 'Profile saved successfully.')
		return redirect('profile_detail')

	profile = Candidate.objects.filter(user_id=user).first()
	return render(request, 'app/profile_create.html', {
		'user': user,
		'profile_type': 'candidate',
		'profile': profile,
	})


def profile_detail(request):
	user = get_session_user(request)
	if not user:
		return redirect('signin')

	profile, profile_type = get_profile_for_user(user)
	if not profile:
		if user.role == 'company':
			return redirect('company_profile_edit')
		return redirect('profile_edit')

	return render(request, 'app/profile_detail.html', {
		'user': user,
		'profile_type': profile_type,
		'profile': profile,
	})


def profile_delete(request):
	if request.method != 'POST':
		return redirect('profile_detail')

	user = get_session_user(request)
	if not user:
		return redirect('signin')

	profile, profile_type = get_profile_for_user(user)
	if profile:
		profile.delete()

	messages.success(request, 'Profile deleted successfully.')
	if user.role == 'company':
		return redirect('company_profile_edit')
	return redirect('profile_edit')


# ── Company Pages ──

def company_profile_edit(request):
	user = get_session_user(request)
	if not user:
		return redirect('signin')
	if user.role != 'company':
		messages.error(request, 'This page is only available for company accounts.')
		return redirect('candidate_jobs')
	company = Company.objects.filter(user_id=user).first()

	if request.method == 'POST':
		common_data = {
			'firstname': request.POST.get('firstname', '').strip(),
			'lastname': request.POST.get('lastname', '').strip(),
			'contact': request.POST.get('contact', '').strip(),
			'state': request.POST.get('state', '').strip(),
			'city': request.POST.get('city', '').strip(),
			'address': request.POST.get('address', '').strip(),
			'company_name': request.POST.get('company_name', '').strip(),
		}
		logo_pic = request.FILES.get('logo_pic')
		if logo_pic:
			common_data['logo_pic'] = logo_pic

		Company.objects.update_or_create(user_id=user, defaults=common_data)
		messages.success(request, 'Company profile updated successfully.')
		return redirect('company_dashboard')

	return render(request, 'app/company/profile_form.html', {
		'user': user,
		'company': company,
		'profile_type': 'company',
		'profile': company,
		'company_active': 'profile',
	})


def company_dashboard(request):
	user, company, response = require_company(request)
	if response:
		return response

	total_candidates = Candidate.objects.count()
	total_companies = Company.objects.count()
	total_jobs = JobDetails.objects.filter(user_id=user).count()
	recent_jobs = JobDetails.objects.filter(user_id=user).order_by('-is_created')[:5]

	return render(request, 'app/company/dashboard.html', {
		'user': user,
		'company': company,
		'company_active': 'dashboard',
		'total_candidates': total_candidates,
		'total_companies': total_companies,
		'total_jobs': total_jobs,
		'recent_jobs': recent_jobs,
	})


def company_job_list(request):
	user, company, response = require_company(request)
	if response:
		return response

	jobs = JobDetails.objects.filter(user_id=user).order_by('-is_created')
	return render(request, 'app/company/job_list.html', {
		'user': user,
		'company': company,
		'jobs': jobs,
		'company_active': 'jobs',
	})


def company_job_form(request, job_id=None):
	user, company, response = require_company(request)
	if response:
		return response

	job = None
	if job_id:
		job = get_object_or_404(JobDetails, pk=job_id, user_id=user)

	if request.method == 'POST':
		job_data = {
			'jobname': request.POST.get('jobname', '').strip(),
			'companyname': request.POST.get('companyname', '').strip(),
			'companyaddress': request.POST.get('companyaddress', '').strip(),
			'jobdescription': request.POST.get('jobdescription', '').strip(),
			'qualification': request.POST.get('qualification', '').strip(),
			'responsibilities': request.POST.get('responsibilities', '').strip(),
			'location': request.POST.get('location', '').strip(),
			'companywebsite': request.POST.get('companywebsite', '').strip(),
			'companyemail': request.POST.get('companyemail', '').strip(),
			'companycontact': request.POST.get('companycontact', '').strip(),
			'salarypackage': request.POST.get('salarypackage', '').strip(),
		}

		# Validate experience as integer
		try:
			job_data['experience'] = int(request.POST.get('experience', 0))
		except (ValueError, TypeError):
			messages.error(request, 'Experience must be a number.')
			return render(request, 'app/company/job_form.html', {
				'user': user,
				'company': company,
				'job': job,
				'form_data': request.POST,
				'company_active': 'jobs',
			})

		if job:
			# Update existing job
			for key, value in job_data.items():
				setattr(job, key, value)
			job.save()
		else:
			# Create new job
			job = JobDetails.objects.create(
				user_id=user,
				company=company,
				**job_data,
			)

		messages.success(request, 'Job post saved successfully.')
		return redirect('company_job_list')

	# Pre-fill company info for new jobs
	form_data = {}
	if job:
		form_data = {
			'jobname': job.jobname,
			'companyname': job.companyname,
			'companyaddress': job.companyaddress,
			'jobdescription': job.jobdescription,
			'qualification': job.qualification,
			'responsibilities': job.responsibilities,
			'location': job.location,
			'companywebsite': job.companywebsite,
			'companyemail': job.companyemail,
			'companycontact': job.companycontact,
			'salarypackage': job.salarypackage,
			'experience': job.experience,
		}
	else:
		form_data = {
			'companyname': company.company_name,
			'companyaddress': company.address,
			'companyemail': user.email,
			'companycontact': company.contact,
			'location': company.city,
		}

	return render(request, 'app/company/job_form.html', {
		'user': user,
		'company': company,
		'job': job,
		'form_data': form_data,
		'company_active': 'jobs',
	})


def company_job_delete(request, job_id):
	user, company, response = require_company(request)
	if response:
		return response

	job = get_object_or_404(JobDetails, pk=job_id, user_id=user)
	if request.method == 'POST':
		job.delete()
		messages.success(request, 'Job post deleted successfully.')
	return redirect('company_job_list')


def company_applicants(request):
	user, company, response = require_company(request)
	if response:
		return response

	applications = JobApplication.objects.filter(company=company).select_related('job', 'candidate', 'user_id').order_by('-is_created')
	return render(request, 'app/company/applicants.html', {
		'user': user,
		'company': company,
		'applications': applications,
		'company_active': 'applicants',
	})


# ── Candidate Pages ──

def candidate_jobs(request):
	user, response = require_candidate(request)
	if response:
		return response

	jobs = JobDetails.objects.select_related('company').order_by('-is_created')
	return render(request, 'app/candidate/job_list.html', {
		'user': user,
		'jobs': jobs,
	})


def candidate_job_detail(request, job_id):
	user, response = require_candidate(request)
	if response:
		return response

	job = get_object_or_404(JobDetails.objects.select_related('company'), pk=job_id)
	has_applied = JobApplication.objects.filter(job=job, user_id=user).exists()
	return render(request, 'app/candidate/job_detail.html', {
		'user': user,
		'job': job,
		'has_applied': has_applied,
	})


def candidate_job_apply(request, job_id):
	user, response = require_candidate(request)
	if response:
		return response

	candidate = Candidate.objects.filter(user_id=user).first()
	if not candidate:
		messages.error(request, 'Please update your candidate profile before applying.')
		return redirect('profile_edit')

	job = get_object_or_404(JobDetails.objects.select_related('company'), pk=job_id)
	if JobApplication.objects.filter(job=job, user_id=user).exists():
		messages.error(request, 'You have already applied for this job.')
		return redirect('candidate_job_detail', job_id=job.id)

	if request.method == 'POST':
		# Validate experience as integer
		try:
			experience = int(request.POST.get('experience', 0))
		except (ValueError, TypeError):
			messages.error(request, 'Experience must be a number.')
			return render(request, 'app/candidate/apply_form.html', {
				'user': user,
				'candidate': candidate,
				'job': job,
				'form_data': request.POST,
			})

		application_data = {
			'job': job,
			'company': job.company,
			'candidate': candidate,
			'user_id': user,
			'fullname': request.POST.get('fullname', '').strip(),
			'email': request.POST.get('email', '').strip(),
			'contact': request.POST.get('contact', '').strip(),
			'state': request.POST.get('state', '').strip(),
			'city': request.POST.get('city', '').strip(),
			'address': request.POST.get('address', '').strip(),
			'qualification': request.POST.get('qualification', '').strip(),
			'education': request.POST.get('education', '').strip(),
			'website': request.POST.get('website', '').strip(),
			'min_salary': request.POST.get('min_salary', '').strip(),
			'max_salary': request.POST.get('max_salary', '').strip(),
			'gender': request.POST.get('gender', '').strip(),
			'experience': experience,
			'skills': request.POST.get('skills', '').strip(),
			'cover_letter': request.POST.get('cover_letter', '').strip(),
		}

		resume = request.FILES.get('resume')
		if resume:
			application_data['resume'] = resume

		JobApplication.objects.create(**application_data)
		messages.success(request, 'Job applied successfully.')
		return redirect('candidate_job_detail', job_id=job.id)

	# Pre-fill from candidate profile
	form_data = {
		'fullname': f'{candidate.firstname} {candidate.lastname}'.strip(),
		'email': user.email,
		'contact': candidate.contact,
		'state': candidate.state,
		'city': candidate.city,
		'address': candidate.address,
		'gender': candidate.gender,
	}

	return render(request, 'app/candidate/apply_form.html', {
		'user': user,
		'candidate': candidate,
		'job': job,
		'form_data': form_data,
	})


# ── Admin Portal Views ──

def require_admin(request):
	if not request.session.get('admin_logged_in'):
		return redirect('admin_login')
	return None


def admin_login(request):
	if request.session.get('admin_logged_in'):
		return redirect('admin_dashboard')

	if request.method == 'POST':
		email = request.POST.get('email', '').strip()
		password = request.POST.get('password', '')

		if email == 'admin@gmail.com' and password == 'admin123':
			request.session['admin_logged_in'] = True
			messages.success(request, 'Successfully logged in as administrator.')
			return redirect('admin_dashboard')
		else:
			messages.error(request, 'Invalid admin email or password.')

	return render(request, 'app/admin/login.html')


def admin_logout(request):
	if 'admin_logged_in' in request.session:
		del request.session['admin_logged_in']
	messages.success(request, 'Signed out of admin portal.')
	return redirect('admin_login')


def admin_dashboard(request):
	check = require_admin(request)
	if check:
		return check

	total_candidates = UserMaster.objects.filter(role='candidate').count()
	total_companies = UserMaster.objects.filter(role='company').count()
	total_jobs = JobDetails.objects.count()
	total_applications = JobApplication.objects.count()

	# Get recent registrations
	recent_candidates = list(UserMaster.objects.filter(role='candidate').order_by('-is_created')[:5])
	recent_companies = list(UserMaster.objects.filter(role='company').order_by('-is_created')[:5])

	# Build maps for profile name mapping
	candidate_ids = [c.id for c in recent_candidates]
	company_ids = [c.id for c in recent_companies]

	candidate_profiles = {c.user_id_id: c for c in Candidate.objects.filter(user_id_id__in=candidate_ids)}
	company_profiles = {c.user_id_id: c for c in Company.objects.filter(user_id_id__in=company_ids)}

	for cand in recent_candidates:
		profile = candidate_profiles.get(cand.id)
		cand.profile_name = f"{profile.firstname} {profile.lastname}" if profile else "No Profile Yet"

	for comp in recent_companies:
		profile = company_profiles.get(comp.id)
		comp.profile_name = profile.company_name if profile else "No Profile Yet"

	return render(request, 'app/admin/dashboard.html', {
		'admin_active': 'dashboard',
		'total_candidates': total_candidates,
		'total_companies': total_companies,
		'total_jobs': total_jobs,
		'total_applications': total_applications,
		'recent_candidates': recent_candidates,
		'recent_companies': recent_companies,
	})


def admin_candidates(request):
	check = require_admin(request)
	if check:
		return check

	candidates = UserMaster.objects.filter(role='candidate').order_by('-is_created')
	profiles = {c.user_id_id: c for c in Candidate.objects.all()}
	for user in candidates:
		user.profile = profiles.get(user.id)

	return render(request, 'app/admin/candidates.html', {
		'admin_active': 'candidates',
		'candidates': candidates,
	})


def admin_companies(request):
	check = require_admin(request)
	if check:
		return check

	companies = UserMaster.objects.filter(role='company').order_by('-is_created')
	profiles = {c.user_id_id: c for c in Company.objects.all()}
	for user in companies:
		user.profile = profiles.get(user.id)

	return render(request, 'app/admin/companies.html', {
		'admin_active': 'companies',
		'companies': companies,
	})


def admin_jobs(request):
	check = require_admin(request)
	if check:
		return check

	jobs = JobDetails.objects.select_related('company').order_by('-is_created')
	return render(request, 'app/admin/job_list.html', {
		'admin_active': 'jobs',
		'jobs': jobs,
	})


def admin_applications(request):
	check = require_admin(request)
	if check:
		return check

	applications = JobApplication.objects.select_related('job', 'candidate').order_by('-is_created')
	return render(request, 'app/admin/applicants.html', {
		'admin_active': 'applications',
		'applications': applications,
	})


def admin_toggle_verification(request, user_id):
	check = require_admin(request)
	if check:
		return check

	if request.method == 'POST':
		user = get_object_or_404(UserMaster, pk=user_id)
		user.is_verified = not user.is_verified
		user.save()
		messages.success(request, f'Verification status for {user.email} updated to {user.is_verified}.')
		
		if user.role == 'company':
			return redirect('admin_companies')
		return redirect('admin_candidates')
	return redirect('admin_dashboard')


def admin_delete_user(request, user_id):
	check = require_admin(request)
	if check:
		return check

	if request.method == 'POST':
		user = get_object_or_404(UserMaster, pk=user_id)
		email = user.email
		role = user.role
		user.delete()
		messages.success(request, f'User account {email} and all associated data deleted successfully.')
		
		if role == 'company':
			return redirect('admin_companies')
		return redirect('admin_candidates')
	return redirect('admin_dashboard')


def admin_delete_job(request, job_id):
	check = require_admin(request)
	if check:
		return check

	if request.method == 'POST':
		job = get_object_or_404(JobDetails, pk=job_id)
		job_title = job.jobname
		job.delete()
		messages.success(request, f'Job post "{job_title}" deleted successfully.')
	return redirect('admin_jobs')


def admin_delete_application(request, app_id):
	check = require_admin(request)
	if check:
		return check

	if request.method == 'POST':
		application = get_object_or_404(JobApplication, pk=app_id)
		fullname = application.fullname
		jobname = application.job.jobname
		application.delete()
		messages.success(request, f'Application from {fullname} for "{jobname}" deleted successfully.')
	return redirect('admin_applications')

