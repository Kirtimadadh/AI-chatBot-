print("AI Chatbot Started!")
print("Type 'bye' to exit.\n")

# Bot memory
memory = {
    "hello": "Hi! How are you?",
    "how are you": "I am fine ",
    "your name": "I am Python Bot "
}

while True:


    msg = input("You: ").lower()

    # Exit condition
    if msg == "bye":
        print("Bot: Goodbye ")
        break

    # If bot knows answer
    elif msg in memory:
        print("Bot:", memory[msg])

    # If bot does not know
    else:
        print("Bot: I don't know this yet ")

        teach = input("Can you teach me the reply? ").strip()

        # Invalid replies
        if teach == "":
            print("Bot: Empty reply not saved ")

        elif teach.lower() in ["no", "nope", "i won't teach you", "no, i won't teach you"]:
            print("Bot: Okay Maybe next time.")

        else:
            # Store valid reply
            memory[msg] = teach
            print("Bot: Thanks! I learned something new ")