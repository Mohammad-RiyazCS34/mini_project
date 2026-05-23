from resume_reader import read_resume
from interviewer import ask_ai
resume=read_resume("resumes/Riyaz_Ravoof_Resume.pdf")
prompt = f"""
You are an AI Interview Preparation Assistant.

Analyze this resume carefully.

Give output ONLY in this format:

Resume Score: ?/100

Strengths:
- point 1
- point 2
- point 3

Missing Skills:
- point 1
- point 2

Suggestions:
- point 1
- point 2

Interview Questions:
1.
2.
3.

Resume:
{resume}
"""
response=ask_ai(prompt)
print(response)