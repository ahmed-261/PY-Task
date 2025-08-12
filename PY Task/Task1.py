def main():
    user_name = None
    base_questions = {
        "what is your name": "I am a simple chatbot!",
        "whats your name": "I am a simple chatbot!",
        "who are you": "I am a simple chatbot!",
        "what is my name": (lambda: f"Your name is {user_name}!" if user_name else "I don't know your name yet."),
        "whats my name": (lambda: f"Your name is {user_name}!" if user_name else "I don't know your name yet."),
        "how are you": "I'm doing well, thank you!",
        "hello": "Hello!",
        "hi": "Hi there!",
        "bye": "Goodbye!",
        "goodbye": "Goodbye!",
    }
    operators = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b if b != 0 else "Error: Division by zero",
        'add': lambda a, b: a + b,
        'plus': lambda a, b: a + b,
        'sum': lambda a, b: a + b,
        'subtract': lambda a, b: a - b,
        'minus': lambda a, b: a - b,
        'difference': lambda a, b: a - b,
        'multiply': lambda a, b: a * b,
        'times': lambda a, b: a * b,
        'product': lambda a, b: a * b,
        'divide': lambda a, b: a / b if b != 0 else "Error: Division by zero",
        'over': lambda a, b: a / b if b != 0 else "Error: Division by zero",
    }
    triggers = ["my name is", "i am", "this is", "call me", "set name"]
    print("Bot: Hello! I'm a simple chatbot. You can tell me your name, ask math questions, or chat with me.")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print("Bot: Goodbye!")
            break
        if user_name is None:
            input_lower = user_input.lower()
            for trigger in triggers:
                if trigger in input_lower:
                    index = input_lower.find(trigger)
                    name_candidate = user_input[index + len(trigger):].strip()
                    if name_candidate:
                        user_name = name_candidate
                        print(f"Bot: Nice to meet you, {user_name}!")
                        break
        math_result = None
        operator_symbols = ['+', '-', '*', '/']
        for op_sym in operator_symbols:
            if op_sym in user_input:
                parts = user_input.split(op_sym, 1)
                if len(parts) == 2:
                    left_str, right_str = parts[0].strip(), parts[1].strip()
                    try:
                        left_num = float(left_str)
                        right_num = float(right_str)
                        func = operators.get(op_sym)
                        if func:
                            math_result = func(left_num, right_num)
                            break
                    except ValueError:
                        continue
        if math_result is None:
            tokens = user_input.split()
            numbers = []
            op_word = None
            for token in tokens:
                clean_token = token.rstrip('?!.,;:')
                try:
                    num = float(clean_token)
                    numbers.append(num)
                except ValueError:
                    if clean_token.lower() in operators:
                        op_word = clean_token.lower()
            if len(numbers) >= 2 and op_word:
                func = operators.get(op_word)
                if func:
                    math_result = func(numbers[0], numbers[1])
        if math_result is not None:
            print(f"Bot: The result is {math_result}")
            continue
        normalized_input = user_input.strip().lower().rstrip('?').strip()
        if normalized_input in base_questions:
            answer = base_questions[normalized_input]
            if callable(answer):
                answer = answer()
            print(f"Bot: {answer}")
            continue
        print("Bot: I'm not sure how to respond. You can ask me math questions, tell me your name, or say hello!")
if __name__ == "__main__":
    main()