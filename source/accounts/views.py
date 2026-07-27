from django.contrib.auth import login, get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse
from django.views import View
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView

from django.db.models import Q

from accounts.forms import MyUserCreationForm, UserUpdateForm


User = get_user_model()

class RegisterView(CreateView):
    model = User
    template_name = 'accounts/registration.html'
    form_class = MyUserCreationForm

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(self.get_success_url())

    def get_success_url(self):
        return reverse('forum_app:topic_list')

class UserDetailView(LoginRequiredMixin, DetailView):
    model = User
    template_name = 'accounts/user_detail.html'
    context_object_name = 'profile'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        publications = context["profile"].topic.order_by('-created_at')
        paginator = Paginator(publications, 5)
        page_number = self.request.GET.get('page', 1)
        page = paginator.get_page(page_number)
        context['page_obj'] = page
        context['topics'] = page.object_list
        context['is_paginated'] = page.has_other_pages()
        return context

