import random
from app.constants import GREETINGS 

class Greeting:
    def greeting(self, user :str) -> str:
        return f"{self.random_greeting()} {user.title} nice to meet you!" 
    
    def random_greeting(self) -> str:
        return  random.choice(GREETINGS)
