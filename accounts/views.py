from django.shortcuts import render, redirect
from django.contrib.auth import logout, login, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import UserRegistrationForm, ProfileUpdateForm, PasswordChangeForm
from .models import Profile


def signup(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            return redirect('accounts:login')
    else:
        form = UserRegistrationForm()
    return render(request, 'accounts/signup.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect("listings:listing_list")


@login_required
def my_page(request):
    user = request.user

    # 프로필 안전하게 get_or_create
    profile, created = Profile.objects.get_or_create(user=user)

    profile_form = ProfileUpdateForm(instance=profile)
    password_form = PasswordChangeForm(user=user)

    if request.method == 'POST':
        profile_form = ProfileUpdateForm(request.POST, instance=profile)
        password_form = PasswordChangeForm(user=user, data=request.POST)

        if profile_form.is_valid():
            profile_form.save()

        if password_form.is_valid():
            password_form.save()
            update_session_auth_hash(request, password_form.user)
            messages.success(request, '비밀번호가 성공적으로 변경되었습니다.')
        else:
            if request.POST.get('old_password'):
                messages.error(request, '비밀번호 변경 실패. 다시 확인해주세요.')

    return render(request, 'accounts/my_page.html', {
        'profile_form': profile_form,
        'password_form': password_form,
    })
