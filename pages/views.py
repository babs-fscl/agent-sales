from django.shortcuts import render

def landing_home(request):
    return render(request, 'pages/landing.html')
