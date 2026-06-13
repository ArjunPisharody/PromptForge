from config import llm

def generate_variants(user_prompt):

    prompt = f"""
    Generate 3 improved prompt variations.

    Original Prompt:
    {user_prompt}

    Requirements:
    - Each version should be different
    - Improve clarity
    - Improve specificity

    Return only the prompts.
    One prompt per line.
    """

    response = llm.invoke(prompt)

    variants = [
        p.strip()
        for p in response.content.split("\n")
        if p.strip()
    ]

    return variants