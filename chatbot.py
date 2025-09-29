def chatbot():
    print("Chatbot started! Type 'bye' anytime to exit.")
    while True:
        userInput = input('You: ').lower()
        if userInput == 'hello':
            print('Chatbot: Hi!')
        elif userInput == 'how are you':
            print('Chatbot: I\'m fine, thanks!')
        elif userInput == 'bye':
            print('Chatbot: Goodbye!')
            break
        else: 
            print('Chatbot: Hmm, I didn\'t get that. Try asking something else!')
            userInput = input('Enter your input: ').lower()
            
chatbot()