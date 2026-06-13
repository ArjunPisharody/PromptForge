from config import llm

def evaluate_prompt(prompt):

    response = llm.invoke(prompt)

    return response.content