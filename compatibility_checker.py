from openai import OpenAI
from file_reader import read_pdf, read_file
from mcq_generator import generate_mcqs

# Initialize OpenAI client
client = OpenAI()

def analyze_compatibility(job_pdf, resume_file):
    """Compare job description and resume for compatibility"""
    try:
        # Read files
        job_description = read_pdf(job_pdf)
        resume_text = read_file(resume_file)

        if not job_description or not resume_text:
            print("❌ Could not extract text from one of the files.")
            return

        print("⏳ Sending Job Description and Resume to OpenAI...\n")

        # Step 1: Compatibility Analysis
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {"role": "system", "content": "You are an expert HR assistant that evaluates resumes against job descriptions."},
                {"role": "user", "content": f"""
Job Description:
{job_description}

Candidate Resume:
{resume_text}

Analyze the resume against the job description and provide results in the following structured format:

### Compatibility Analysis
- Compatibility Score: (0-100)
- Primary Match (must-have skills/requirements found):
- Primary Miss (must-have skills/requirements missing):
- Secondary Match (nice-to-have skills found):
- Secondary Miss (nice-to-have skills missing):
- Experience Level Match:
- Other Relevant Details:
- Final Recommendation:
"""}
            ],
            max_tokens=1000
        )

        # Extract analysis
        analysis = response.choices[0].message.content
        print("✅ Compatibility Analysis:\n")
        print(analysis)

        # Step 2: Generate MCQs + Save to JSON
        print("\n⏳ Generating MCQs based on matches...\n")
        mcqs = generate_mcqs(analysis, output_file="mcqs.json")

        print("✅ MCQs Generated:\n")
        print(mcqs)

    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    job_pdf_file = "ML_Engineer_with_MLOps.pdf"
    resume_file = "Deva.pdf"  # can also be "candidate_resume.docx"
    analyze_compatibility(job_pdf_file, resume_file)
