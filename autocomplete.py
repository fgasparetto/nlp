def auto_complete_text(prompt):
    """
    Provide auto-completion for the text prompt using an Italian model.

    Args:
    - prompt (str): The prompt text for auto-completion.

    Returns:
    - result: The auto-completed text.
    """
    from transformers import pipeline

    text_generator = pipeline("text-generation", model="Ermilov/dino-t5-base-turbo-it-eurorack-style-generator")

    result = text_generator(prompt, max_length=50)
    return result[0]['generated_text']

# Usage
prompt = "C'era una volta,"
result = auto_complete_text(prompt)
print(result)

