from typing import List, Optional


class ResponseBuilder:
    @staticmethod
    def create(elements: dict):
        return elements, False

class FailureBuilder:
    @staticmethod
    def create(elements: dict):
        return elements, True

class MessageBuilder:
    @staticmethod
    def create(messages: List[str]):
        return "\n\n".join(messages).strip()



if __name__ == "__main__":
    #print(ResponseBuilder.create("execute_command", "lol/xd/wow", "Hello World!"))
    print(MessageBuilder.create([
        "Hello World!",
        "My name is bingo!",
        "I am good."
    ]))