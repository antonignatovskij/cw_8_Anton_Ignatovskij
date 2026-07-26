from django import forms
from forum_app.models import Topic

class TopicForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    class Meta:
        model = Topic
        fields = ('image', 'description')