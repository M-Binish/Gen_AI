from docx import Document

doc = Document()
doc.add_heading("John Doe", level=0)
doc.add_paragraph("Experienced Software Engineer with a strong background in Python, Streamlit, and Machine Learning.")
doc.add_heading("Skills", level=1)
doc.add_paragraph("Python, JavaScript, Streamlit, CrewAI, LangChain, HTML, CSS, SQL, Docker")
doc.add_heading("Experience", level=1)
doc.add_paragraph("Software Engineer at TechCorp (2024 - Present)\nBuilt AI assistant web applications using Streamlit and CrewAI.")
doc.add_heading("Education", level=1)
doc.add_paragraph("B.S. in Computer Science")

doc.save("dummy_resume.docx")
print("dummy_resume.docx created successfully!")
