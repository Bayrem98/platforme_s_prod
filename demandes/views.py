from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def liste_demandes(request):
    return render(request, "demandes/liste.html")
