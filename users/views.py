from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import AccountForm

@login_required
def edit_account(request):
    user = request.user

    if request.method == 'POST':
        form = AccountForm(request.POST, request.FILES, instance=user)
        if form.is_valid():
            form.save()
            print("✅ Форма сохранена!")
            return redirect('edit_account')
        else:
            print("❌ Ошибка в форме:", form.errors)
    else:
        form = AccountForm(instance=user)

    return render(request, 'users/edit_account.html', {'form': form})
