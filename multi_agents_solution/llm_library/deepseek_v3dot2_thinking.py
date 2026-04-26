from multi_agents_solution.config_persistence import shared_config_persistence as shared_config
from multi_agents_solution.llm import Llm

class DeepSeekV3dot2Thinking:
    @staticmethod
    def deepinfra_openrouter():
        return Llm(
            model="deepseek/deepseek-v3.2-exp",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
            extra_body={
                "reasoning": {"effort": "high"},
                "include_reasoning": True,
                'provider': {
                    'only': [
                        'DeepSeek'
                    ]
                }
            }
        )
    @staticmethod
    def deepseek_openrouter():
        return Llm(
            model="deepseek/deepseek-v3.2-exp",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
            extra_body={
                "reasoning": {"effort": "high"},
                "include_reasoning": True,
                'provider': {
                    'only': [
                        'DeepSeek'
                    ]
                }
            }
        )
    @staticmethod
    def openrouter():
        return Llm(
            model="deepseek/deepseek-v3.2-exp",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
            extra_body={
                "reasoning": {"effort": "high"},
                "include_reasoning": True
            }
        )
    @staticmethod
    def nanogpt():
        return Llm(
            model="deepseek-ai/deepseek-v3.2-exp-thinking",
            base_url=shared_config.get("auth.nano_gpt_base_url"),
            api_key=shared_config.get("auth.nano_gpt_api_key"),
            extra_body={
                "reasoning": {"effort": "high", "exclude": True},
                "include_reasoning": True
            }
        )