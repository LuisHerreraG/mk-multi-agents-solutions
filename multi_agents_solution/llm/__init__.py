import datetime
from openai import OpenAI

class Llm:
    def __init__(
            self,
            model,
            base_url,
            api_key,
            extra_body=None,
            stream=True
    ):
        if extra_body is None:
            extra_body = {}
        self.model = model
        self.client = OpenAI(
            base_url=base_url,
            api_key=api_key,
            max_retries=5,
        )
        self.stream = stream
        self.extra_body = extra_body
        self.conversation = []
        self.conversation_init = False
        self.inference_history = []

    def set_conversation(self, conversation):
        old_conversation = self.conversation
        self.conversation = conversation
        self.inference_history.append({
            "action": "conversation_changed",
            "old": old_conversation,
            "new": conversation,
            "created_at": datetime.datetime.now(),
        })

    def append_conversation(self, message):
        old_conversation = self.conversation
        self.conversation.append(message)
        self.inference_history.append({
            "action": "conversation_appended",
            "before": old_conversation,
            "added": message,
            "created_at": datetime.datetime.now(),
        })

    def extend_conversation(self, messages):
        old_conversation = self.conversation
        self.conversation.extend(messages)
        self.inference_history.append({
            "action": "conversation_extended",
            "before": old_conversation,
            "added": messages,
            "created_at": datetime.datetime.now(),
        })

    def set_conversation_init(self, conversation_init):
        old_conversation_init = self.conversation_init
        self.conversation_init = conversation_init
        self.inference_history.append({
            "action": "conversation_init_changed",
            "old": old_conversation_init,
            "new": conversation_init,
            "created_at": datetime.datetime.now(),
        })

    def inference(self, new_message = None, entirety = False):
        if new_message:
            self.conversation.append(new_message)
        completion = self.client.chat.completions.create(
            extra_body=self.extra_body,
            model=self.model,
            messages=self.conversation,
            stream=self.stream,
        )
        self.inference_history.append({
            "action": "inference",
            "completion": completion,
        })
        if entirety:
            return completion
        return completion.choices[0].message

if __name__ == "__main__":
    from multi_agents_solution.llm_library import DeepSeekV3dot2Instruct

    llm = DeepSeekV3dot2Instruct.nanogpt()
    llm.stream = False

    print(llm.inference([
        {"role": "user", "content": "hello!"}
    ]))

    print(list(filter(lambda x: x['action'] == 'inference', llm.inference_history)))


