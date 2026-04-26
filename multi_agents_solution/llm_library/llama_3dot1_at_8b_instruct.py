from multi_agents_solution.config_persistence import shared_config_persistence as shared_config
from multi_agents_solution.llm import Llm

class Llama3dot1at8bInstruct:
    @staticmethod
    def openrouter():
        return Llm(
            model="meta-llama/llama-3.1-8b-instruct",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
        )
    @staticmethod
    def deepinfra_openrouter():
        return Llm(
            model="meta-llama/llama-3.1-8b-instruct",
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
            model="meta-llama/llama-3.1-8b-instruct",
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
