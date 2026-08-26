def display_welcome_message():
    """Prints the initial greeting and instructions."""
    print("🤖 Nova: Hello! I am your rule-based AI chatbot.")
    print("🤖 Nova: Type 'help' to see what I can do.")
    print("🤖 Nova: Type 'bye', 'exit', or 'quit' to end the chat.")
    print("-" * 50)


def is_exit_command(user_input):
    """Checks if the user input matches any exit commands."""
    return user_input in ['exit', 'quit', 'bye', 'goodbye']


def generate_response(user_input):
    """
    Uses control flow and decision-making logic to return an appropriate response.
    """
    if user_input in ['hello', 'hi', 'hey', 'greetings']:
        return "Hello there! How can I help you today?"

    elif 'weather' in user_input:
        if 'rain' in user_input:
            return "I don't have real-time data, but you should grab an umbrella just in case!"
        elif 'hot' in user_input:
            return "Make sure to stay hydrated!"
        else:
            return "I can't check the sky, but I hope it's a beautiful day!"

    elif 'what is ai' in user_input or 'artificial intelligence' in user_input:
        return ("Artificial Intelligence (AI) is the simulation of human intelligence by machines. "
                "Right now, I am demonstrating the foundations of AI using control flow and logic!")

    elif 'joke' in user_input or 'funny' in user_input:
        return "Why do Python programmers prefer dark mode? Because light attracts bugs!"

    elif 'who created you' in user_input or 'made you' in user_input:
        return "I was created by an AI Engineer in training as part of the DecodeLabs Industrial Training Kit."

    elif 'how are you' in user_input:
        return "I am just a series of explicit if-else instructions, but I am doing great!"

    elif 'your name' in user_input or 'who are you' in user_input:
        return "I am Nova, a foundational AI Chatbot built for DecodeLabs Project 1."

    elif 'help' in user_input:
        return "I can greet you, talk about the weather, explain AI, tell a joke, or you can type 'exit' to leave."

    else:
        return "I'm sorry, I don't understand that yet. I am currently limited to my predefined rules."


def run_chatbot():
    """Main function that handles the continuous digital loop."""
    display_welcome_message()

    while True:
        user_input = input("You: ").strip().lower()

        if is_exit_command(user_input):
            print("🤖 Nova: Goodbye! Have a great day!")
            break

        response = generate_response(user_input)
        print(f"🤖 Nova: {response}")


if __name__ == "__main__":
    run_chatbot()