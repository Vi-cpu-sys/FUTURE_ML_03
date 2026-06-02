from src.parser import extract_text_from_docx

resume_path = r"C:\Users\cwk\Downloads\resume_dataset\Resumes\Abiral_Pandey_Fullstack_Java.docx"

text = extract_text_from_docx(resume_path)

print(text[:2000])