# Simple Medical Chatbot

def medical_chatbot():
    print("🤖 Hi! I'm your Medical Chatbot.")
    print("Ask me about common symptoms or type 'exit' to quit.\n")

    while True:
        user = input("You: ").lower()

        if user == "exit":
            print("Chatbot: Take care! Stay healthy ❤️")
            break

        elif "fever" in user:
            print("Chatbot: It might be a viral infection. Drink plenty of fluids and rest. See a doctor if it lasts more than 3 days.")

        elif "headache" in user:
            print("Chatbot: Try resting in a quiet room and drink water. If it’s severe or frequent, consult a doctor.")

        elif "cough" in user:
            print("Chatbot: It could be due to cold or throat infection. Drink warm water and avoid cold drinks.")

        elif "stomach pain" in user or "abdominal pain" in user:
            print("Chatbot: You may have indigestion. Avoid spicy food and rest. If pain continues, visit a doctor.")

        elif "cold" in user:
            print("Chatbot: Rest well, stay hydrated, and take steam inhalation for relief.")

        elif "vomiting" in user:
            print("Chatbot: Drink oral rehydration solution (ORS). If vomiting continues, visit a nearby clinic.")

        else:
            print("Chatbot: Sorry, I don't have info about that. Please consult a medical professional.")

medical_chatbot()
