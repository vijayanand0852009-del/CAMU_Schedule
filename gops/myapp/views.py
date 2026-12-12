from django.shortcuts import render


def schedule(request):
    """Render the responsive Bootstrap CAMU Schedule timetable page."""
    return render(request, 'myapp/index.html')
