from django.shortcuts import render


# Create your views here.

def profile(request):
    context = {
        'name': 'Mohamed Sharkawy',
        'bio': 'A passionate backend developer learning Django.',
        'skills': ['Python', 'Django', 'HTML', 'CSS', 'JavaScript']
    }
    return render(request, 'profile.html', context)
