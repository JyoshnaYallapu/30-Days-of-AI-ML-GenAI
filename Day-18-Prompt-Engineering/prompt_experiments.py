
# Day 18 - Prompt Engineering and Structured Prompts

import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# 1. Load an instruction-following model
model_name = "google/flan-t5-small"

print("Loading model:", model_name)

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

model.eval()

# 2. Function to generate a response
def generate_response(prompt):

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=100,
            do_sample=False
        )

    response = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return response


# 3. Experiment 1: Basic Prompt
basic_prompt = "Explain machine learning."

print("\n--- BASIC PROMPT ---")
print("Prompt:", basic_prompt)
print("Response:", generate_response(basic_prompt))


# 4. Experiment 2: Role-based Prompt
role_prompt = """
Act as a computer science teacher.
Explain machine learning to a beginner
using simple language.
"""

print("\n--- ROLE-BASED PROMPT ---")
print("Prompt:", role_prompt)
print("Response:", generate_response(role_prompt))


# 5. Experiment 3: Structured Prompt
structured_prompt = """
Role: You are a computer science teacher.

Context: The student is a beginner learning AI.

Task: Explain machine learning.

Output format:
1. Definition
2. Three simple applications
3. One real-world example

Use simple English.
"""

print("\n--- STRUCTURED PROMPT ---")
print("Prompt:", structured_prompt)
print("Response:", generate_response(structured_prompt))


# 6. Experiment 4: Few-shot Prompting
few_shot_prompt = """
Classify each sentence as Positive or Negative.

Example 1:
Sentence: I love learning Python.
Sentiment: Positive

Example 2:
Sentence: This task is very frustrating.
Sentiment: Negative

Now classify:
Sentence: I enjoy building AI projects.
Sentiment:
"""

print("\n--- FEW-SHOT PROMPT ---")
print("Prompt:", few_shot_prompt)
print("Response:", generate_response(few_shot_prompt))


# 7. Experiment 5: Output Constraints
constrained_prompt = """
Explain Artificial Intelligence.

Requirements:
- Use exactly three bullet points.
- Each bullet must contain one short sentence.
- Use simple English.
"""

print("\n--- OUTPUT-CONSTRAINED PROMPT ---")
print("Prompt:", constrained_prompt)
print("Response:", generate_response(constrained_prompt))


# 8. Compare prompts
prompts = {
    "Basic": basic_prompt,
    "Role-based": role_prompt,
    "Structured": structured_prompt,
    "Few-shot": few_shot_prompt,
    "Output-constrained": constrained_prompt
}

print("\n--- PROMPT EXPERIMENT SUMMARY ---")

for prompt_type, prompt in prompts.items():
    response = generate_response(prompt)

    print(f"\n{prompt_type} Prompt:")
    print(response)

print("\nPrompt engineering experiments completed!")
