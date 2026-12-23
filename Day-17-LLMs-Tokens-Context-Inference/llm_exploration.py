
# Day 17 - Exploring Large Language Models (LLMs)

import torch

from transformers import AutoTokenizer, AutoModelForCausalLM

# 1. Load a pretrained language model
model_name = "distilgpt2"

print("Loading model:", model_name)

tokenizer = AutoTokenizer.from_pretrained(model_name)

model = AutoModelForCausalLM.from_pretrained(model_name)

# Use CPU for this beginner experiment
model.eval()

# 2. Understand tokenization
prompt = "Artificial Intelligence is changing the world."

tokens = tokenizer.tokenize(prompt)
token_ids = tokenizer.encode(prompt)

print("\nORIGINAL TEXT:")
print(prompt)

print("\nTOKENS:")
print(tokens)

print("\nTOKEN IDs:")
print(token_ids)

print("\nNUMBER OF TOKENS:")
print(len(token_ids))

# 3. Understand the context window
context_window = model.config.n_positions

print("\nCONTEXT WINDOW:")
print(context_window, "tokens")

print("\nREMAINING INPUT CAPACITY (before generation):")
print(context_window - len(token_ids), "tokens")

# 4. Understand model parameters
total_parameters = sum(
    parameter.numel()
    for parameter in model.parameters()
)

trainable_parameters = sum(
    parameter.numel()
    for parameter in model.parameters()
    if parameter.requires_grad
)

print("\nMODEL PARAMETERS:")
print(f"Total parameters: {total_parameters:,}")
print(f"Trainable parameters: {trainable_parameters:,}")

# 5. Perform inference (text generation)
prompt = "Machine Learning is useful because"

inputs = tokenizer(
    prompt,
    return_tensors="pt"
)

# Generate new text using the pretrained model
with torch.no_grad():

    output_ids = model.generate(
        **inputs,
        max_new_tokens=60,
        do_sample=True,
        temperature=0.7,
        top_p=0.9,
        pad_token_id=tokenizer.eos_token_id
    )

# Decode token IDs into readable text
generated_text = tokenizer.decode(
    output_ids[0],
    skip_special_tokens=True
)

print("\nPROMPT:")
print(prompt)

print("\nGENERATED TEXT:")
print(generated_text)

# 6. Compare generation settings
print("\nGENERATION SETTINGS:")
print("Maximum new tokens:", 60)
print("Temperature:", 0.7)
print("Top-p:", 0.9)

print("\nLLM exploration completed!")
