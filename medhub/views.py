from django.shortcuts import render

def home(request):
    """
    Landing page for MedHub
    """
    return render(request, 'medhub_app/home.html')


def documents(request):
    """
    Medical PDFs and documents (placeholder for now)
    """
    return render(request, 'medhub_app/documents.html')


def histology(request):
    """
    Histology slides & images (placeholder)
    """
    return render(request, 'medhub_app/histology.html')


def videos(request):
    """
    Video resources & study links (placeholder)
    """
    return render(request, 'medhub_app/videos.html')
