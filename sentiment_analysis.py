def sentiment_analysis(text):
    """
    Perform sentiment analysis on the input text using the sentiment-analysis model.

    Args:
    - text (str): The input text for sentiment analysis.

    Returns:
    - result: The sentiment analysis result for the input text.
    """
    from transformers import pipeline

    sentiment_analysis = pipeline("sentiment-analysis", model="MilaNLProc/bertino-sentiment")

    result = sentiment_analysis(text)
    return result

# Usage
text = "I love using transformers library!"
result = sentiment_analysis(text)
print(result)

