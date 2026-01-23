from google import genai
import config

client = genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text

    except Exception:
        # Demo responses based on prompt quality
        if len(prompt.split()) < 4:
            return "This response is very general and lacks detail because the prompt is vague."

        elif "because" in prompt.lower() or "for" in prompt.lower():
            return "This response is more focused and detailed because the prompt is specific."

        else:
            return (
                "This response is highly relevant and tailored because the prompt includes "
                "clear context, audience, and purpose."
            )


def silly_prompt():
    print("Welcome to the AI Prompt Engineering Tutorial")
    print("In this activity, we will learn about:")
    print("• Clarity and specificity")
    print("• Contextual information in crafting prompts for AI\n")

    vague_prompt = input("Please enter a vague prompt (e.g., 'Tell me about technology'): ")

    print(f"\nYour vague prompt: {vague_prompt}")
    vague_response = generate_response(vague_prompt)
    print("\nAI's response to the vague prompt:")
    print(vague_response)

    specific_prompt = input("\nNow, make your prompt more specific: ")
    print(f"\nYour specific prompt: {specific_prompt}")
    specific_response = generate_response(specific_prompt)
    print("\nAI's response to the specific prompt:")
    print(specific_response)

    contextual_prompt = input("\nNow, add context to your specific prompt: ")
    print(f"\nYour contextual prompt: {contextual_prompt}")
    contextual_response = generate_response(contextual_prompt)
    print("\nAI's response to the contextual prompt:")
    print(contextual_response)

    print("\n--- Reflection ---")
    print("1. How did the AI's response change when the prompt was made more specific?")
    print("2. How did the AI's response improve with the added context?")
    print("3. Which prompt produced the most relevant and tailored response? Why?")

if __name__ == "__main__":
    silly_prompt()
