
# Day 18 – Prompt Engineering and Structured Prompts

## Topics Covered

- Introduction to Prompt Engineering
- Writing Effective Prompts
- Zero-shot Prompting
- Few-shot Prompting
- Role-based Prompting
- Structured Prompts
- Context and Instructions
- Output Constraints
- Prompt Comparison

## 1. What is a Prompt?

A prompt is the input or instruction provided
to an AI model to guide its response.

Example:

"Explain Artificial Intelligence."

The model uses the prompt as context
to generate a response.

## 2. What is Prompt Engineering?

Prompt Engineering is the process of designing,
structuring and improving prompts to obtain
more useful and relevant outputs from an AI model.

It is useful in:
- AI chatbots
- Content Generation
- Question Answering
- Code Generation
- Text Summarization
- AI-powered applications

## 3. Zero-shot Prompting

Zero-shot prompting means asking a model
to perform a task without providing examples.

Example:

"Classify this sentence as positive or negative:
I love learning Python."

The model attempts the task using its
pretrained knowledge.

## 4. Few-shot Prompting

Few-shot prompting provides a small number
of examples before asking the model to perform
a similar task.

Example:

Sentence: I love Python.
Sentiment: Positive

Sentence: I dislike errors.
Sentiment: Negative

Sentence: I enjoy AI.
Sentiment: Positive

Examples help demonstrate the expected pattern.

## 5. Role-based Prompting

Role-based prompting assigns a role to the model
to guide its response.

Example:

"Act as a computer science teacher.
Explain machine learning to a beginner."

The role provides additional context
for the requested response.

## 6. Structured Prompts

A structured prompt organizes instructions
into clearly defined sections.

Common components:

### Role
Defines the role the model should take.

### Context
Provides background information.

### Task
Clearly explains what the model should do.

### Output Format
Specifies how the response should be presented.

Example:

Role: You are a Python teacher.

Context: The learner is a beginner.

Task: Explain Python lists.

Output Format:
- Definition
- Example
- Three important points

## 7. Output Constraints

Output constraints specify requirements
for the generated response.

Examples:
- Answer in three bullet points.
- Use simple English.
- Keep the response under 100 words.
- Return the result in JSON format.

Clear constraints can make outputs
more consistent and useful.

## 8. Practical Implementation

Experimented with different prompting techniques
using the FLAN-T5-small pretrained model.

### Experiments

1. Basic Prompt
2. Role-based Prompt
3. Structured Prompt
4. Few-shot Prompt
5. Output-constrained Prompt

### Workflow

1. Load the pretrained tokenizer.
2. Load the FLAN-T5-small model.
3. Write different prompts for similar tasks.
4. Tokenize each prompt.
5. Generate responses using the model.
6. Compare the outputs.

## 9. Important Hugging Face Functions

- AutoTokenizer.from_pretrained(): Loads a tokenizer.
- AutoModelForSeq2SeqLM.from_pretrained(): Loads a sequence-to-sequence model.
- tokenizer(): Converts text into model inputs.
- model.generate(): Generates a response.
- tokenizer.decode(): Converts generated token IDs into text.

## Key Takeaways

- A prompt guides the model's response.
- Clear instructions improve task understanding.
- Zero-shot prompting uses no examples.
- Few-shot prompting provides examples.
- Role-based prompting provides a role and context.
- Structured prompts organize instructions.
- Output constraints specify the expected format.
- Different prompts can produce different responses.

## Tools & Libraries

- Python
- PyTorch
- Hugging Face Transformers
- FLAN-T5-small
