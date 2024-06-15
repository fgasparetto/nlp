from django import forms
from .models import NLPForm
from transformers import AutoModelForQuestionAnswering, AutoTokenizer
from huggingface_hub import HfApi, ModelFilter


class NLPFormForm(forms.ModelForm):
    @staticmethod
    def get_available_models():
        available_models = []

        api = HfApi()
        models = api.list_models(language="it", task="question-answering")
        models_list = list(models)
        print(len(models_list))
        available_models.append((0,'Choose a model'))
        for model_name in models_list:
            try:
                available_models.append((model_name.id, model_name.id))
            except Exception as e:
                pass
        return available_models
    model_choices = get_available_models()
    model = forms.ChoiceField(choices=model_choices)

    class Meta:
        model = NLPForm
        fields = ['context', 'question', 'nlp_model']
