import streamlit as st
from prompts.generator import generate_variants
from prompts.evaluator import evaluate_prompt
from prompts.scorer import score_response

st.set_page_config(
    page_title="PromptForge",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ PromptForge")
st.subheader("Prompt Evaluation & Optimization Platform")

user_prompt = st.text_area(
    "Enter your prompt",
    height=120
)

if st.button("Generate & Evaluate"):

    if not user_prompt.strip():
        st.warning("Please enter a prompt.")
        st.stop()

    with st.spinner("Generating prompt variants..."):

        variants = generate_variants(user_prompt)

    results = []

    for i, prompt in enumerate(variants, start=1):

        with st.spinner(f"Evaluating Prompt {i}..."):

            response = evaluate_prompt(prompt)

            score = score_response(
                user_prompt,
                prompt,
                response
            )

            results.append({
                "prompt": prompt,
                "response": response,
                "score": score
            })

    st.success("Evaluation Complete!")

    st.divider()

    for i, result in enumerate(results, start=1):

        st.subheader(f"Variant {i}")

        st.markdown("### Prompt")
        st.code(result["prompt"])

        st.markdown("### Score")
        st.text(result["score"])

        st.markdown("### Response")
        st.write(result["response"])

        st.divider()