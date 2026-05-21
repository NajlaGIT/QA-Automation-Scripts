# from __future__ import annotations
#
# import os                        # help to interact with computer OS.
# import requests                  # for communication of online services, and websites.
# from openai import AzureOpenAI   # for connection of AI models, here we are using AzureOpenAI provided by MS
#
#
# # --- 1 CONFIGURATION ---
# CHATBOT_API_URL = "https://staggateway.hypernymbiz.com/smart-service-agent/api/v1/chat/"
# OPENAI_API_KEY = "abc123secret"
#
# # Static payload data
# # standard e.g "identity card" that your AI user will always show to the chatbot for conversation
# STATIC_PAYLOAD = {
    "user_id": "4a89a54a-4b93-4acd-b983-68a10cdce488",

    "business_id": "2",
    "session_id": "0000000005",
    "name": "Automated Tester",
    "email": "chatbottesting123@yopmail.com",
    "phone": "1234567890",
    "language": "english",
    "timezone": "Asia/Karachi"
}

# set up the connection for AI model
client = AzureOpenAI(
    # base_url="https://hn-ai-smart-service.openai.azure.com/openai/deployments/gpt-4o",
    azure_endpoint="https://hn-ai-smart-service.openai.azure.com/",
    api_key="abc123322",
    api_version="2025-01-01-preview",
)


def call_chatbot_api(user_message: str) -> str | None:           # Expects a message only, must be in string (text), and also return the piece of string or none.
    """Sends a message to the chatbot API and returns the response."""
    payload = STATIC_PAYLOAD.copy()
    payload["message"] = user_message

    try:
        response = requests.post(CHATBOT_API_URL, json=payload)   # Sends msg on chatbot api url in the specified format.
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        response_data = response.json()  # Response Msg conversion into Json
        if response_data.get("status") == 1000 and "data" in response_data:   # checking the response code and data
            return response_data["data"]
        else:
            print(f"API returned a non-success status: {response_data}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Error calling chatbot API: {e}")
        return None

# What "human user" (your AI) should say next in the conversation.
def generate_next_user_message(conversation_history: list, test_scenario: str) -> str:
    """Uses an LLM to generate the next user message based on the conversation."""
    # The system prompt defines the LLM's role and goal
    system_prompt = f"""
    You are an AI testing a customer service chatbot. 
    Your goal is to test this scenario: '{test_scenario}'.
    You must act like a human user. Keep your responses concise and natural.
    Based on the conversation history, provide only the next single message you would send.
    Once the goal is completed, you can gracefully say thank you and end the conversation when the response has
    any closing msg for example, bye or thank you or have a nice day etc by returning just this text 'GOAL_ACHIEVED'.
    Do not add any extra commentary or labels like "User:".
    """
    messages = [{"role": "system", "content": system_prompt}]
    # Add the conversation history to the messages
    for entry in conversation_history:
        messages.append({"role": entry["role"], "content": entry["content"]})
    try:
        completion = client.chat.completions.create(
            model="gpt-4o",  # Or "gpt-4" for higher quality
            messages=messages,
            temperature=0.7,  # A little creativity low means more predictable
            max_tokens=50      
        )
        next_message = completion.choices[0].message.content.strip()
        return next_message
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        return "quit"  # Exit loop on error


# --- 3. MAIN CONVERSATION LOOP ---
if __name__ == "__main__":
    conversation_history = []
    # Define the goal for this test run
    # You can change this to test different functionalities
    scenario_goal = "Book an appointment for a dermatologist for tomorrow."
    print(f"--- Starting Test ---")
    print(f"SCENARIO: {scenario_goal}\n")
    # Start the conversation
    next_message = "Hi"
    # Run the conversation for a maximum of N turns
    for turn in range(20):
        print(f"User: {next_message}")
        conversation_history.append({"role": "user", "content": next_message})

        # Get chatbot response
        bot_response = call_chatbot_api(next_message)
        if not bot_response:
            print("--- Test failed: Could not get response from chatbot. ---")
            break
        print(f"Chatbot: {bot_response}")
        conversation_history.append({"role": "assistant", "content": bot_response})
        # Check if conversation should end
        # Generate the next user message
        next_message = generate_next_user_message(conversation_history, scenario_goal)
        if next_message == "GOAL_ACHIEVED":
            break
        print("-" * 20)

    print("\n--- Final Conversation History ---")
    for entry in conversation_history:
        print(f"{entry['role'].capitalize()}: {entry['content']}")