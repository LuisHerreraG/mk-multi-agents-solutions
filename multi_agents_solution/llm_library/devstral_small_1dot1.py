from multi_agents_solution.config_persistence import shared_config_persistence as shared_config
from multi_agents_solution.llm import Llm

class DevstralSmall1dot1:
    @staticmethod
    def openrouter():
        return Llm(
            model="mistralai/devstral-small",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
        )
    @staticmethod
    def deepinfra_openrouter():
        return Llm(
            model="mistralai/devstral-small",
            base_url=shared_config.get("auth.openrouter_base_url"),
            api_key=shared_config.get("auth.openrouter_api_key"),
            extra_body={
                'provider': {
                    'only': [
                        'deepinfra'
                    ]
                }
            }
        )
