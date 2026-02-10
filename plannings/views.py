from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def liste_plannings(request):
    return render(request, "plannings/liste.html")
