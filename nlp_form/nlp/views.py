from django.shortcuts import render
from transformers import pipeline
from pygments import highlight
from pygments.lexers import JsonLexer
from pygments.formatters import TerminalFormatter
import json


# Create your views here.
from .forms import NLPFormForm

def nlp_form_view(request):
    response = ""
    if request.method == 'POST':
        form = NLPFormForm(request.POST)
        if form.is_valid():
            question_answering = pipeline("question-answering", model="deepset/roberta-base-squad2", tokenizer="deepset/roberta-base-squad2")
            context = form.cleaned_data['context']
            question = form.cleaned_data['question']
            response = question_answering(question=question, context=context)
    else:
        form = NLPFormForm()

    return render(request, 'nlp/nlp_form.html', {'form': form, 'response': response})
