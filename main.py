intro = input("Would you like to play a German trivia game? ").strip().lower()
while intro not in ("yes", "no"):
    print("Please answer yes or no.")
    intro = input("Would you like to play a German trivia game? ").strip().lower()

if intro == "yes":
    score = 0

    answer1 = input("What is the capital of Germany? ").strip()
    if answer1.lower() == "berlin":
        print("Correct!")
        score += 1
    else:
        print("Incorrect the answer was Berlin.")
    print("Your current score is", score)

    answer2 = input("What is the German word for hello? ").strip()
    if answer2.lower() == "hallo":
        print("Correct!")
        score += 1
    else:
        print("Incorrect the answer was Hallo")
    print("Your current score is", str(score) + ".")

    answer3 = input('How do you say "my name is" in German? ').strip()
    if answer3.lower() == "mein name ist":
        print("Correct!")
        score += 1
    else:
        print("Incorrect the answer was Mein Name ist")

    print("You scored", score, "out of 3!")
elif intro == "no":
    print("Goodbye!")
