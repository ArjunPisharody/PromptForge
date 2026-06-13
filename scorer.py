from config import llm

def score_response(original_prompt, improved_prompt, response):

    evaluation_prompt = f"""
    You are an expert prompt engineer.

    Original Prompt:
    {original_prompt}

    Improved Prompt:
    {improved_prompt}

    Response:
    {response}

    Score the response from 1-100 on:

    1. Clarity
    2. Completeness
    3. Relevance
    4. Structure

    Return ONLY:

    SCORE: <number>

    REASON:
    <short explanation>
    """

    result = llm.invoke(evaluation_prompt)

    return result.content