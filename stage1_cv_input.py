import streamlit as st
from io import BytesIO
from pypdf import PdfReader
from docx import Document

st.set_page_config(
    page_title="Interview Universe",
    page_icon="🌌",
    layout="wide"
)

st.title("🌌 Interview Universe")
st.write("Tailor your CV. Meet the panel. Understand your fit.")

st.subheader("Stage 1: Your CV and target role")

cv_file = st.file_uploader(
    "Upload your CV",
    type=["txt", "pdf", "docx"]
)

job_description = st.text_area(
    "Paste the job description",
    height=250
)

if st.button("Check inputs"):
    if cv_file is None:
        st.warning("Please upload your CV.")

    elif not job_description.strip():
        st.warning("Please paste the job description.")

    else:
        try:
            file_bytes = cv_file.getvalue()
            extension = cv_file.name.rsplit(".", 1)[-1].lower()

            if extension == "txt":
                cv_text = file_bytes.decode("utf-8-sig")

            elif extension == "pdf":
                reader = PdfReader(BytesIO(file_bytes))
                cv_text = "\n".join(
                    page.extract_text() or ""
                    for page in reader.pages
                )

            else:
                document = Document(BytesIO(file_bytes))

                paragraphs = [
                    paragraph.text
                    for paragraph in document.paragraphs
                ]

                table_rows = [
                    " | ".join(cell.text for cell in row.cells)
                    for table in document.tables
                    for row in table.rows
                ]

                cv_text = "\n".join(paragraphs + table_rows)

            if not cv_text.strip():
                st.warning(
                    "No readable text found. "
                    "Try a text-based PDF, TXT, or DOCX file."
                )

            else:
                st.session_state["cv_text"] = cv_text
                st.session_state["job_description"] = (
                    job_description.strip()
                )

                st.success("Your CV was read successfully.")

                st.text_area(
                    "Extracted CV preview",
                    value=cv_text,
                    height=300,
                    disabled=True
                )

        except Exception:
            st.error(
                "Could not read this file. "
                "Try a text-based PDF, UTF-8 TXT, or DOCX file."
            )