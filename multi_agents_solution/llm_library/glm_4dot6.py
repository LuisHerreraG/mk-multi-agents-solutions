from multi_agents_solution.config_persistence import shared_config_persistence as shared_config
from multi_agents_solution.llm import Llm

class Glm4dot6:
    @staticmethod
    def nanogpt_instruct():
        return Llm(
            model="z-ai/glm-4.6",
            base_url=shared_config.get("auth.nano_gpt_base_url"),
            api_key=shared_config.get("auth.nano_gpt_api_key"),
        )
    @staticmethod
    def nanogpt_reasoning():
        return Llm(
            model="z-ai/glm-4.6:thinking",
            base_url=shared_config.get("auth.nano_gpt_base_url"),
            api_key=shared_config.get("auth.nano_gpt_api_key"),
            extra_body={
                "reasoning": {"effort": "high", "exclude": True},
                "include_reasoning": True
            }
        )