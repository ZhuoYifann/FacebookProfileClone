from django.shortcuts import render, redirect
from .models import Profile

def profile(request):
    user_profile, created = Profile.objects.get_or_create(
        id=1,
        defaults={'name': 'Carl Angelo'}
    )

    if request.method == 'POST':
        print("FILES:", request.FILES)

        user_profile.name = request.POST.get('name', 'Shin')
        user_profile.bio = request.POST.get('bio', '')

        if request.FILES.get('profile_picture'):
            user_profile.profile_picture = request.FILES['profile_picture']
            print("IMAGE RECEIVED!")

        user_profile.save()
        print("SAVED IMAGE:", user_profile.profile_picture)

        return redirect('profile')

    return render(request, 'profile.html', {
        'profile': user_profile
    })