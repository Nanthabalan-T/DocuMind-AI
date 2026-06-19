import streamlit as st
import requests

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📄",
    layout="wide"
)

st.title("📄 DocuMind AI")

tab1, tab2 = st.tabs(["Ask Question", "Analytics"])

with tab1:

    st.subheader("Ask Questions From Document")

    question = st.text_area(
        "Enter your question"
    )

    if st.button("Ask"):

        if question:

            with st.spinner("Generating Answer..."):

                response = requests.post(
                    "http://127.0.0.1:8000/ask",
                    json={
                        "question": question
                    }
                )

                data = response.json()

                st.success("Answer Generated")

                st.write("### Answer")
                st.write(data["answer"])

                st.write("### Source Chunks")   

                for source in data["sources"]:
                    st.info(source[:500])

with tab2:

    st.subheader("Analytics")

    try:

        response = requests.get(
            "http://127.0.0.1:8000/analytics"
        )

        data = response.json()

        st.metric(
            "Total Queries",
            data["total_queries"]
        )

        st.write("Latest Question")

        st.info(
            data["latest_question"]
        )

        st.write("Timestamp")

        st.write(
            data["timestamp"]
        )

    except:

        st.error(
            "Backend not running"
        )