from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView, DeleteView, UpdateView
from forum_app.models import Answer, Topic
from forum_app.forms import AnswerForm


class AnswerCreateView(LoginRequiredMixin, CreateView):
    model = Answer
    template_name = 'forum/answer_create.html'
    form_class = AnswerForm

    def form_valid(self, form):
        answer = form.save(commit=False)
        topic = get_object_or_404(Topic, pk=self.kwargs["pk"])
        answer.topic = topic
        answer.author = self.request.user
        answer.save()
        return redirect('forum_app:detail', pk=answer.topic.pk)


class AnswerDeleteView(LoginRequiredMixin, DeleteView):
    model = Answer
    permission_required = 'forum_app.delete_answer'

    def get_success_url(self):
        return reverse('forum_app:detail',kwargs={'pk': self.object.topic.pk})


class AnswerUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'forum/answer_update.html'
    model = Answer
    form_class = AnswerForm
    context_object_name = 'answer'


    def get_success_url(self):
        return reverse('forum_app:detail',kwargs={'pk': self.object.topic.pk})

