import random


def main():
    """Play a simple number guessing game.

    The program selects a random integer between 1 and 100 (inclusive) and
    prompts the user to guess the number. After each guess, the program will
    inform the player whether their guess is too low, too high, or correct.
    The game continues until the correct number is guessed.
    """
    target = random.randint(1, 100)
    attempts = 0

    print("숫자 맞추기 게임에 오신 것을 환영합니다!")
    print("1부터 100 사이의 숫자를 맞춰보세요.")

    while True:
        try:
            guess = int(input("숫자를 입력하세요: "))
        except ValueError:
            print("유효한 정수를 입력하세요.")
            continue

        attempts += 1

        if guess < target:
            print("너무 낮습니다. 다시 시도해보세요.")
        elif guess > target:
            print("너무 높습니다. 다시 시도해보세요.")
        else:
            print(f"정답입니다! 시도 횟수: {attempts}")
            break


if __name__ == "__main__":
    main()
