import streamlit as st
from embedding_model import Embedder
from skill_extraction import extract_skills
from similarity import calculate_similarity

st.title("📄 Resume–JD Match Analyzer")

# User Inputs
resume_text = st.text_area("Paste your Resume text here")
jd_text = st.text_area("Paste the Job Description here")

if st.button("Analyze Match"):
    if resume_text and jd_text:
        embedder = Embedder()
        resume_emb = embedder.get_embedding(resume_text)
        jd_emb = embedder.get_embedding(jd_text)

        # Skill extraction
        resume_skills = extract_skills(resume_text)
        jd_skills = extract_skills(jd_text)
        matched_skills = set(resume_skills).intersection(set(jd_skills))
        missing_skills = set(jd_skills) - set(resume_skills)

        # Similarity
        score = calculate_similarity(resume_emb, jd_emb) * 100

        # Output
        st.subheader(f"🔎 Match Score: {score:.2f}%")
        st.write(f"✅ Matched Skills: {', '.join(matched_skills) if matched_skills else 'None'}")
        st.write(f"❌ Missing Skills: {', '.join(missing_skills) if missing_skills else 'None'}")

        # Improvement suggestions
        st.subheader("📌 Suggestions to Improve Your Resume")
        if missing_skills:
            st.info(f"Consider adding these skills if you have relevant experience: {', '.join(missing_skills)}")
        if score < 70:
            st.info("Try adding more details about your projects, work experience, and technical achievements to align better with the JD.")
        if "years" in jd_text.lower() and "year" not in resume_text.lower():
            st.info("The job description mentions years of experience. Add your work experience duration if applicable.")

        if score > 70:
            st.success("✅ Your resume is a good fit for this job!")
        else:
            st.warning("⚠️ Your resume needs improvement for this job.")
    else:
        st.error("Please paste both Resume and Job Description!")
