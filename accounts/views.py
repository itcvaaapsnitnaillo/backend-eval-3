from django.shortcuts import render

# Create your views here.
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

ECOERENGI_GROUP = "EcoerengiWorkers"

@login_required
def redirect_by_group(request):
    if request.user.groups.filter(name=ECOERENGI_GROUP).exists():
        return redirect('catalogo:index') 
    else:
        return redirect('cliente:index')