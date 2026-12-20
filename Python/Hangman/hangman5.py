import requests

def get_random_word():
    response = requests.get("https://randomapi.dev/api/words?count=1").json()
    return response['data'][0]['word']

def get_letter():
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1:
            print("Enter exactly one letter.")
            continue

        if not ("a" <= guess <= "z"):
            print("Enter a letter from a to z.")
            continue

        break

    return guess

def main():
    random_word = get_random_word()
    underscores = ["_"] * len(random_word)
    letter_bank = []

    attempts = 6
    while attempts > 0:
        current_word = " ".join(underscores)
        print(current_word)

        guess = get_letter()
        while guess in letter_bank:
            print("You cannot guess the same letter.")
            guess = get_letter()

        letter_bank.append(guess)

        if guess in random_word:
            for i in range(len(random_word)):
                if guess == random_word[i]:
                    underscores[i] = guess
        else:
            attempts -= 1

        if "".join(underscores) == random_word:
            print(f"You won, the word was {random_word}!")
            break

        print(f"\nLetter bank: {", ".join(letter_bank)}")
        print(f"Attempts left: {attempts}")

    if attempts == 0:
        print(f"You lost, the word was {random_word}")


if __name__ == "__main__":
    main()
