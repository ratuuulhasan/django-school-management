from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
def user_login(req):
    if req.method=="POST":
        username=req.POST.get('u')
        upass=req.POST.get('p')
        luser=authenticate(username=username,password=upass)
        if luser is not None:
            login(req,luser)
            return redirect('home')
    return render(req, 'login.html')

def user_logout(req):
    logout(req)
    return redirect('login')

def signup(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('login')

    else:

        form = UserCreationForm()

    return render(
        request,
        'signup.html',
        {'form': form}
    )