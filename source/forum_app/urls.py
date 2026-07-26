from django.urls import path
from forum_app.views import (
    TopicListView,
    TopicCreateView,
)

app_name = 'forum_app'

urlpatterns = [
    path('', TopicListView.as_view(), name='topic_list'),
    path('create/', TopicCreateView.as_view(), name='create'),
]