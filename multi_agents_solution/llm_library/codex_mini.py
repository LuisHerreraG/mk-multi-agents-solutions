from multi_agents_solution.config_persistence import shared_config_persistence as shared_config
from multi_agents_solution.llm import Llm

class CodexMini:
    @staticmethod
    def plus_subscription_high():
        return Llm(
            model="gpt-5-codex",
            base_url=shared_config.get("auth.chatgpt_plus_base_url"),
            api_key='any',
        )
