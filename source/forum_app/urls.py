from django.urls import path
from forum_app.views import (
    TopicListView,
    TopicCreateView,
    TopicDetailView,
    AnswerCreateView,
    TopicUpdateView,
    TopicDeleteView,
    AnswerDeleteView,
    AnswerUpdateView,

)

app_name = 'forum_app'

urlpatterns = [
    path('', TopicListView.as_view(), name='topic_list'),
    path('topic/create/', TopicCreateView.as_view(), name='create'),
    path('topic/<int:pk>/detail/', TopicDetailView.as_view(), name='detail'),
    path('topic/<int:pk>/answer/create/', AnswerCreateView.as_view(), name='answer_create'),
    path('topic/<int:pk>/answer/delete/', AnswerDeleteView.as_view(), name='answer_delete'),
    path('topic/<int:pk>/answer/update/', AnswerUpdateView.as_view(), name='answer_update'),
    path('topic/<int:pk>/delete/', TopicDeleteView.as_view(), name='delete'),
    path('topic/<int:pk>/update/', TopicUpdateView.as_view(), name='update'),
]