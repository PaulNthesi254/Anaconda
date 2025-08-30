# Simple Multiple Choice Quiz

questions = [
    ["What does 'print()' do in Python?", ["Saves a file", "Displays output", "Creates variable", "Imports module"], 2],
    ["Which movie won Best Picture in 2020?", ["1917", "Joker", "Parasite", "Once Upon a Time"], 3],
    ["What is the largest planet?", ["Saturn", "Jupiter", "Neptune", "Earth"], 2],
    ["Which creates a function in Python?", ["function", "def", "create", "make"], 2],
    ["Who directed 'Inception'?", ["Spielberg", "Nolan", "Scorsese", "Tarantino"], 2]
]

def play_quiz():
    score = 0
    
    for i, (question, options, correct) in enumerate(questions, 1):
        print(f"\nQuestion {i}: {question}")
        for j, option in enumerate(options, 1):
            print(f"{j}. {option}")
        
        answer = int(input("Your choice (1-4): "))
        
        if answer == correct:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Answer was: {options[correct-1]}")
    
    print(f"\nYour score: {score}/{len(questions)}")
    return score

# Main game
while True:
    play_quiz()
    if input("\nPlay again? (y/n): ").lower() != 'y':
        break
print("Thanks for playing!")