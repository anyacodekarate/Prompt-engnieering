from google import genai
import config

client=genai.Client(api_key=config.GEMINI_API_KEY)

def generate_response(prompt):
    response=client.models.generate_content(
        model="gemini-2.0-flash",
        contents=prompt
    )
    return response.text

def silly_prompt():
    print("Welcome to the AI prompt Engineering Tutorial")
    print("In this activity , we will learn about **Clarity and specificity, ** Contextual Information in carfting prompts for AI")
    print("\n Lets start by crafting a vague prompt , making it more specific, then adding context")
    vague_prompt=input("\n please enter a vague prompt (e.g., 'Tell me about technoloy')")

    print(f"\n Your vague prompt :{vague_prompt}")
    vague_response=generate_response(vague_prompt)
    print("\n AIs response to the vague prompt:")
    print(vague_response)

    specific_prompt=input("\n NOW ,  make your prompt more specific")
    print(f"\n Your specific prompt: {specific_prompt}")
    specific_response=generate_response(specific_prompt)
    print("\n AIS response to the specific prompt")
    print(specific_response)

    contextual_prompt=input("\n now , add context to your specific prompt ")
    print(f"\n Your contextual prompt:{contextual_prompt}")
    contextual_response=generate_response(contextual_prompt)
    print("\n AIs Response the the contextual prompt:")
    print(contextual_prompt)

    print("\n--- Reflection ---")
    print("1. How did the AI's response change when the prompt was made more specific?")
    print("2. How did the AI's response improve with the added context?")
    print("3. Which prompt produced the most relevant and tailored response? Why?")

if __name__=="__main__":
    silly_prompt()