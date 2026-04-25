from app.greeting import Greeting

def main() -> None:
    name: str = input("What is your name? ")
    greeting = Greeting()
    returnResult = greeting.greeting(name)
    print( returnResult)

if __name__ == "__main__":
     main()