from django.db import models


class UserMaster(models.Model):
	email = models.EmailField(max_length=50)
	password = models.CharField(max_length=50)
	otp = models.IntegerField()
	role = models.CharField(max_length=50)
	is_active = models.BooleanField(default=True)
	is_verified = models.BooleanField(default=False)
	is_created = models.DateTimeField(auto_now_add=True)
	is_updated = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.email


class Candidate(models.Model):
	user_id = models.ForeignKey(UserMaster, on_delete=models.CASCADE, null=True, blank=True)
	firstname = models.CharField(max_length=50)
	lastname = models.CharField(max_length=50)
	contact = models.CharField(max_length=50)
	state = models.CharField(max_length=50)
	city = models.CharField(max_length=50)
	address = models.CharField(max_length=150)
	dob = models.CharField(max_length=50)
	gender = models.CharField(max_length=50)
	profile_pic = models.ImageField(upload_to='app/img/candidate', blank=True, null=True)

	def __str__(self):
		return f'{self.firstname} {self.lastname}'


class Company(models.Model):
	user_id = models.ForeignKey(UserMaster, on_delete=models.CASCADE)
	firstname = models.CharField(max_length=50)
	lastname = models.CharField(max_length=50)
	company_name = models.CharField(max_length=150)
	state = models.CharField(max_length=50)
	city = models.CharField(max_length=50)
	contact = models.CharField(max_length=50)
	address = models.CharField(max_length=150)
	logo_pic = models.ImageField(upload_to='app/img/company', blank=True, null=True)

	def __str__(self):
		return self.company_name


class JobDetails(models.Model):
	user_id = models.ForeignKey(UserMaster, on_delete=models.CASCADE)
	company = models.ForeignKey(Company, on_delete=models.CASCADE, null=True, blank=True)
	jobname = models.CharField(max_length=250)
	companyname = models.CharField(max_length=250)
	companyaddress = models.CharField(max_length=250)
	jobdescription = models.TextField(max_length=500)
	qualification = models.CharField(max_length=250)
	responsibilities = models.CharField(max_length=250)
	location = models.CharField(max_length=250)
	companywebsite = models.CharField(max_length=250)
	companyemail = models.CharField(max_length=250)
	companycontact = models.CharField(max_length=20)
	salarypackage = models.CharField(max_length=250)
	experience = models.IntegerField()
	is_created = models.DateTimeField(auto_now_add=True)
	is_updated = models.DateTimeField(auto_now=True)

	def __str__(self):
		return f'{self.jobname} - {self.companyname}'


class JobApplication(models.Model):
	job = models.ForeignKey(JobDetails, on_delete=models.CASCADE)
	company = models.ForeignKey(Company, on_delete=models.CASCADE)
	candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
	user_id = models.ForeignKey(UserMaster, on_delete=models.CASCADE)
	fullname = models.CharField(max_length=150)
	email = models.EmailField(max_length=250)
	contact = models.CharField(max_length=20)
	state = models.CharField(max_length=50)
	city = models.CharField(max_length=50)
	address = models.CharField(max_length=150)
	qualification = models.CharField(max_length=250)
	education = models.CharField(max_length=200, blank=True)
	website = models.CharField(max_length=200, blank=True)
	min_salary = models.CharField(max_length=200, blank=True)
	max_salary = models.CharField(max_length=200, blank=True)
	gender = models.CharField(max_length=200, blank=True)
	experience = models.IntegerField()
	skills = models.CharField(max_length=300)
	resume = models.FileField(upload_to='app/resume', blank=True, null=True)
	cover_letter = models.TextField(max_length=500, blank=True)
	is_created = models.DateTimeField(auto_now_add=True)
	is_updated = models.DateTimeField(auto_now=True)

	class Meta:
		unique_together = ('job', 'user_id')

	def __str__(self):
		return f'{self.fullname} - {self.job.jobname}'
