from app.constants import GREETINGS
from app.greeting import Greeting


def test_random_greeting() -> None:
    greeting = Greeting()
    random_greeting = greeting.random_greeting()
    assert random_greeting in GREETINGS


def test_greeting() -> None:
    greeting = Greeting()
    name = "albert"
    result = greeting.greeting(name)

    assert result.endswith(f"{name.title} nice to meet you!")
    assert result.split()[0] in GREETINGS
