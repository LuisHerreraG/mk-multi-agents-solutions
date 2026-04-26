from multi_agents_solution.config_persistence import shared_config_persistence as shared_config
from multi_agents_solution.llm import Llm

class KimiK2:
    @staticmethod
    def openrouter():
        return Llm(
            model="moonshotai/kimi-k2-0905",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
        )
    @staticmethod
    def moonshot_openrouter():
        return Llm(
            model="moonshotai/kimi-k2-0905",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
            extra_body={
                'provider': {
                    'only': [
                        'moonshotai'
                    ]
                }
            }
        )
    @staticmethod
    def deepinfra_openrouter():
        return Llm(
            model="moonshotai/kimi-k2-0905",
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
    def nanogpt():
        return Llm(
            model="moonshotai/Kimi-K2-Instruct-0905",
            base_url=shared_config.get("auth.nano_gpt_base_url"),
            api_key=shared_config.get("auth.nano_gpt_api_key"),
            extra_body={
                'provider': {
                    'only': [
                        'DeepInfra'
                    ]
                }
            }
        )
