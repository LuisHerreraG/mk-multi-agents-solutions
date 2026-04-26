from multi_agents_solution.config_persistence import shared_config_persistence as shared_config
from multi_agents_solution.llm import Llm

class Dolphin72b:
    @staticmethod
    def nanogpt():
        return Llm(
            model="cognitivecomputations/dolphin-2.9.2-qwen2-72b",
            base_url=shared_config.get("auth.nano_gpt_base_url"),
            api_key=shared_config.get("auth.nano_gpt_api_key"),
        )

if __name__ == "__main__":
    dolphin = Dolphin72b.nanogpt()
    dolphin.inference(
        {"role": "user", "content": "hello!"}
    )