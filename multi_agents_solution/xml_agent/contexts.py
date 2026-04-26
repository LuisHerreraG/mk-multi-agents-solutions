from multi_agents_solution.xml_agent.utils.helper import XmlAgentHelper

class AgentContext:
    pass

class HeaderlessAgentContext(AgentContext):
    def __init__(self):
        self.input_fallback = XmlAgentHelper.headerless_input_fallback
        self.output_fallback = XmlAgentHelper.headerless_output_fallback
        pass

class SingleTurnAgentContext(AgentContext):
    def __init__(self):
        self.input_fallback = XmlAgentHelper.console_input_fallback
        self.output_fallback = XmlAgentHelper.console_output_fallback

class MultiTurnAgentContext(AgentContext):
    def __init__(self):
        self.input_fallback = XmlAgentHelper.console_input_fallback
        self.output_fallback = XmlAgentHelper.console_output_fallback
