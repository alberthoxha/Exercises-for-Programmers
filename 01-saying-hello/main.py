from app.greeting import Greeting


def main() -> None:
    name: str = input("What is your name? ")
    greeting = Greeting()
    return_result = greeting.greeting(name)
    print(return_result)


if __name__ == "__main__":
    main()
