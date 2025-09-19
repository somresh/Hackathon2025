from openai import OpenAI
import json

# Initialize OpenAI client
client = OpenAI()

def generate_mcqs(analysis_text, output_file="mcqs.json"):
    """Generate exactly 10 MCQs each for Primary and Secondary matches"""
    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",  # or gpt-4.1 for stricter adherence
            messages=[
                {"role": "system", "content": "You are a technical interviewer who must always follow instructions exactly."},
                {"role": "user", "content": f"""
Create **exactly 10 MCQs for Primary Matches** and **exactly 10 MCQs for Secondary Matches**. 
Each question must strictly follow this schema:

- "question": string
- "options": object with keys a, b, c, d
- "correct_answer": one of "a","b","c","d"

Return output as **valid JSON only** in this format:

{{
  "primary_mcqs": [
    {{"question": "...", "options": {{"a": "...", "b": "...", "c": "...", "d": "..."}}, "correct_answer": "a"}},
    ...
    (10 items total)
  ],
  "secondary_mcqs": [
    {{"question": "...", "options": {{"a": "...", "b": "...", "c": "...", "d": "..."}}, "correct_answer": "b"}},
    ...
    (10 items total)
  ]
}}

⚠️ Do not include explanations, comments, or fewer than 10 items.
⚠️ If you cannot generate 10 questions, return an empty JSON instead.

Analysis:
{analysis_text}
"""}
            ],
            max_tokens=4000  # increased to allow full output
        )

        mcq_json_text = response.choices[0].message.content

        # Validate JSON
        try:
            mcqs = json.loads(mcq_json_text)

            # Safety check: must be exactly 10 each
            if len(mcqs.get("primary_mcqs", [])) != 10 or len(mcqs.get("secondary_mcqs", [])) != 10:
                print("⚠️ Model did not return exactly 10 questions each. Raw output:")
                print(mcq_json_text)
                return mcq_json_text

        except json.JSONDecodeError:
            print("⚠️ Invalid JSON, printing raw output instead:\n")
            print(mcq_json_text)
            return mcq_json_text

        # Save to file
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(mcqs, f, indent=2)

        print(f"✅ 10 Primary + 10 Secondary MCQs saved to {output_file}")
        return mcqs

    except Exception as e:
        return {"error": str(e)}
