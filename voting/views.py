from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import *
def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('presidents')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})
def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('presidents')
    return render(request, 'login.html')
def logout_view(request):
    logout(request)
    return redirect('login')
def presidents_list(request):
    voting_status = Voting_Status.objects.first()
    presidents = Presidents.objects.all()
    if voting_status and voting_status.is_active:
        presidents = sorted(presidents, key=lambda president: president.like_count, reverse=True)
    return render(request, 'presidents_list.html', {'presidents': presidents, 'voting_status': voting_status})
@login_required
def vote_president(request, president_id, value):
    voting_status = Voting_Status.objects.first()
    if not voting_status or not voting_status.is_active:
        return redirect('presidents')
    president = get_object_or_404(Presidents, pk=president_id)
    value = int(value)
    vote, created = Vote.objects.get_or_create(
        user=request.user,
        president=president,
        defaults={'value': value}
    )
    if not created:
        vote.value = value
        vote.save()
    return redirect('presidents')