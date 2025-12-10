from django.shortcuts import render


def home(request):
    """Landing page for librarians and patrons."""
    return render(request, 'pages/home.html')

