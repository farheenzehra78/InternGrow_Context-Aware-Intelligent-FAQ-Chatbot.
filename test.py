from chatbot import get_answer

while True:
    question = input("You: ")
    print("Bot:", get_answer(question))