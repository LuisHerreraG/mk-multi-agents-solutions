from multi_agents_solution.config_persistence import shared_config_persistence as shared_config
from multi_agents_solution.llm import Llm

class Qwen3at32b:
    @staticmethod
    def openrouter():
        return Llm(
            model="qwen/qwen3-32b",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
        )
    @staticmethod
    def deepinfra_openrouter():
        return Llm(
            model="qwen/qwen3-32b",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
            extra_body={
                'provider': {
                    'only': [
                        'DeepInfra'
                    ]
                }
            }
        )
    @staticmethod
    def cerebras_openrouter():
        return Llm(
            model="qwen/qwen3-32b",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
            extra_body={
                'provider': {
                    'only': [
                        'cerebras'
                    ]
                }
            }
        )
