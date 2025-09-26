from django.shortcuts import render
from .forms import PasswordForm

def password_view(request):

    if request.method == 'POST':
        form = PasswordForm(request.POST)
        if form.is_valid():
            return render(request, 'success.html')
    else:
        form = PasswordForm()
    return render(request, 'password_form.html',
    {'form': form})