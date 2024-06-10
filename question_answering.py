def question_answering(context, question):
    """
    Perform question answering in multiple languages based on the given context and question.

    Args:
    - context (str): The context for question answering.
    - question (str): The question to answer based on the context.

    Returns:
    - result: The answer to the question.
    """
    from transformers import pipeline

    question_answering = pipeline("question-answering", model="mrm8488/bert-multi-cased-finetuned-xquad-tydiqa-goldp",
                                  tokenizer="mrm8488/bert-multi-cased-finetuned-xquad-tydiqa-goldp")

    result = question_answering(question=question, context=context)
    return result

# Usage
context = "The Moon is the natural satellite of Earth."
question = "What is the Moon?"
result = question_answering(context, question)
print(result)

