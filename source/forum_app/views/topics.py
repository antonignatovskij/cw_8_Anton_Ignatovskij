from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.paginator import Paginator
from django.shortcuts import redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from forum_app.models import Topic
from forum_app.forms import TopicForm

class TopicListView(ListView):
    template_name = 'forum/index.html'
    model = Topic
    context_object_name = 'topics'
    paginate_by = 6
    paginate_orphans = 2

    def get_queryset(self):
        return Topic.objects.order_by("-created_at")

class TopicCreateView(LoginRequiredMixin, CreateView):
    model = Topic
    template_name = 'forum/topic_create.html'
    form_class = TopicForm

    def form_valid(self, form):
        topic = form.save(commit=False)
        topic.author = self.request.user
        topic.save()
        return redirect("forum_app:topic_list")

class TopicDetailView(DetailView):
    template_name = "forum/topic_detail.html"
    model = Topic
    context_object_name = "topic"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        answers = self.object.answers.all().order_by("-created_at")
        paginator = Paginator(answers, 4)
        page_number = self.request.GET.get("page")
        page_obj = paginator.get_page(page_number)
        context["answers"] = page_obj
        context["page_obj"] = page_obj
        context["is_paginated"] = page_obj.has_other_pages()
        return context

class TopicUpdateView( LoginRequiredMixin, UpdateView):
    model = Topic
    template_name = 'forum/topic_update.html'
    form_class = TopicForm
    context_object_name = 'topic'

    def get_success_url(self):
        return reverse('forum_app:detail', kwargs={'pk': self.object.pk})


class TopicDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'forum/topic_detail.html'
    model = Topic
    context_object_name = 'topic'
    success_url = reverse_lazy('forum_app:topic_list')
