import streamlit as st

st.title("🌌 Interview Universe")
st.markdown("**A university Generative AI project for structured, job-specific interview preparation.**")
st.info("Interactive key-free sample. All example documents, comparisons, tailored text, and practice prompts below are fictional and hand-authored to illustrate the workflow. This mode does not call AI and does not evaluate real candidates.")
st.page_link("stage5_public.py", label="Open the actual AI app with your own OpenRouter key", icon="🎙️")

screens = st.tabs(["CV & role", "Analysis example", "Tailored CV example", "Practice prompts", "Results example"])

with screens[0]:
    st.subheader("1. Set your direction")
    cv = """Alex Example — Digital Business student
• Built a Python dashboard for a university data project.
• Worked with a four-person team to present findings.
• Experience with Excel and customer-service work.
"""
    role = """Junior data analyst
Required: data analysis, clear communication, teamwork.
Preferred: SQL and experience explaining insights to clients.
"""
    c1,c2=st.columns(2)
    with c1:
        st.markdown("##### Fictional CV")
        st.code(cv, language=None)
        st.download_button("Download fictional CV", cv, "fictional_cv.txt", "text/plain")
    with c2:
        st.markdown("##### Fictional job description")
        st.code(role, language=None)
        st.download_button("Download fictional job description", role, "fictional_role.txt", "text/plain")

with screens[1]:
    st.subheader("2. Understand requirement alignment")
    st.caption("Hand-authored example using the fictional CV and role.")
    st.dataframe([
        {"Requirement": "Data analysis", "Evidence": "Python dashboard project", "Alignment": "Supported"},
        {"Requirement": "Clear communication", "Evidence": "Presented project findings", "Alignment": "Supported"},
        {"Requirement": "Teamwork", "Evidence": "Four-person team", "Alignment": "Supported"},
        {"Requirement": "SQL", "Evidence": "Not stated", "Alignment": "Not evidenced"}
    ], hide_index=True, use_container_width=True)
    st.markdown("**Interview focus:** explain the project goal, personal contribution, and how findings were communicated.")

with screens[2]:
    st.subheader("3. Tailor your CV")
    st.caption("Hand-authored example. No new qualifications are added.")
    st.write("Digital Business student with experience developing a Python dashboard and presenting data findings in a four-person team. Interested in applying analytical and communication skills to entry-level data analysis.")
    st.info("Do not add skills or experiences you cannot support. If an AI suggestion is used, check each statement against the original résumé.")

with screens[3]:
    st.subheader("4. Practice from different perspectives")
    st.caption("These prompts are fixed exercises, not generated questions. Your answer is not evaluated or transmitted to an AI provider.")
    interviewer = st.selectbox("Choose a practice role", ["HR interviewer", "Hiring manager", "Skills interviewer"])
    questions = {
        "HR interviewer": "Tell me why you are interested in this position and how your past experiences prepared you.",
        "Hiring manager": "Describe the problem your dashboard was built to address. What was your contribution?",
        "Skills interviewer": "How would you investigate a suspicious result in a dataset before sharing it?"
    }
    st.markdown("#### " + questions[interviewer])
    answer=st.text_area("Draft a fictional practice response", max_chars=1600, key="sample_answer")
    if st.button("Review these self-check questions"):
        if answer.strip():
            st.success("Response entered. Use the self-check prompts below to improve it; this is not AI feedback.")
        else:
            st.warning("Write a practice response before using the checklist.")
    st.markdown("""- What was the situation or goal?
- What concrete action did you personally take?
- What happened as a result?
- What did you learn?""")

with screens[4]:
    st.subheader("5. Review the rubric")
    st.caption("The original AI app uses this weighted rubric after a complete panel. No score is computed in the key-free walkthrough.")
    st.dataframe([
        {"Criterion":"Required skills","Weight":"40%"},
        {"Criterion":"Concrete examples","Weight":"30%"},
        {"Criterion":"Clarity","Weight":"20%"},
        {"Criterion":"Motivation","Weight":"10%"}
    ], use_container_width=True, hide_index=True)
    st.write("A practice rubric is a coaching aid, not a hiring prediction. Use the live app only with a key and sample/redacted information.")
