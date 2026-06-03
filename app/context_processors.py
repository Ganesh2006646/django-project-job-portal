from .models import Candidate, Company, UserMaster


def auth_context(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return {}

    user = UserMaster.objects.filter(pk=user_id).first()
    if not user:
        return {}

    profile = None
    profile_type = None
    display_name = user.email
    logo_url = 'https://images.unsplash.com/photo-1522071820081-009f0129c71c?auto=format&fit=crop&w=200&q=80'

    if user.role == 'candidate':
        profile = Candidate.objects.filter(user_id=user).first()
        profile_type = 'candidate'
        if profile:
            display_name = f'{profile.firstname} {profile.lastname}'.strip() or user.email
            if profile.profile_pic and hasattr(profile.profile_pic, 'url'):
                logo_url = profile.profile_pic.url
    elif user.role == 'company':
        profile = Company.objects.filter(user_id=user).first()
        profile_type = 'company'
        if profile:
            display_name = profile.company_name or user.email
            if profile.logo_pic and hasattr(profile.logo_pic, 'url'):
                logo_url = profile.logo_pic.url

    return {
        'auth_user': user,
        'auth_profile': profile,
        'auth_profile_type': profile_type,
        'auth_display_name': display_name,
        'auth_logo_url': logo_url,
        'auth_has_profile': profile is not None,
    }
