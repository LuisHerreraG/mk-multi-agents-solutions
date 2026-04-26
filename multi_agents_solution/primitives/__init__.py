from abc import abstractmethod, ABC

from multi_agents_solution.llm import Llm
from multi_agents_solution.xml_agent import MarkdownFormatter


class AiNetworkNode(ABC):
    @abstractmethod
    def single_turn(self, *args, **kwargs):
        pass

    @abstractmethod
    def multi_turn(self, *args, **kwargs):
        pass


class Agent(AiNetworkNode, ABC):
    pass


class LinearAlgorithm(AiNetworkNode, ABC):
    pass


class XmlAgent(Agent):
    def __init__(
            self,
            llm: Llm,
            instructions: str | dict | None = None,
            tools: dict | None = None,
            input_fallback = None,
            output_fallback = None,
            default_formatter = MarkdownFormatter,
            force_tool_call = False,
            converse_fallback = None,
    ):
        # Llm
        self.llm = llm
        # instructions
        if callable(instructions):
            self.instructions = instructions
        else:
            self.instructions = instructions
        # Tools
        if callable(tools):
            self.tools = tools
        else:
            self.tools, self.tools_input, self.tools_output = self._initialize_tools(tools)
        # Input fallback
        self.input_fallback = input_fallback
        # Output fallback
        self.output_fallback = output_fallback
        # Default formatter
        self.default_formatter = default_formatter
        # Force tool call
        self.force_tool_call = force_tool_call
        # Converse fallback
        self.converse_fallback = converse_fallback
        pass

    @staticmethod
    def _initialize_tools(tools):
        tools_group, tools_input, tools_output = {}, {}, {}
        for k, v in tools.items():
            if isinstance(v, dict):
                tools[k] = v.get("__main__")
                if "__input__" in v:
                    tools_input[k] = v["__input__"]
                if "__output__" in v:
                    tools_output[k] = v["__output__"]
            else:
                tools[k] = v
        return tools_group, tools_input, tools_output

    def _undictionarize_instructions(self, instructions):
        template = instructions.get("__main__")
        variables = instructions.get("__variables__")
        return {
            "__main__": template,
            "__variables__": variables,
        }

    def single_turn(self, query=None, query_parser=MarkdownFormatter):
        # STEP 1: Adding query to conversation if init
        # IF FAILURE: It should be catastrophic as it isn't handled by assistant. Errors are handled by the own nature of Python.
        if not self.llm.conversation_init:
            if isinstance(query, dict):
                query = query_parser.from_dict(query)
            self.llm.append_conversation({
                "role": "user",
                "content": query,
            })
            self.llm.conversation_init = True
        # STEP 2: Ready parameters. Errors are handled by the own nature of Python.
        # LLM: Always Llm or Callable
        llm = self.llm() if callable(self.llm) else self.llm
        # Instructions: str | dict | Callable | None => str | None
        instructions = self.instructions() if callable(self.instructions) else self.instructions
        if isinstance(instructions, dict):
            template = instructions.get("__main__")
            variables = instructions.get("__variables__")
            variables = {k: (v() if callable(v) else v) for k, v in variables.items()}
            # TODO: each variable can be a dict of __main__, __turns__. Which means it can be retrieved again.
            instructions = template.format(variables)
        # Tools: dict | None
        tools, tools_input, tools_output = self.tools, self.tools_input, self.tools_output



        # STEP 2: Parsing. Errors must be thrown if no XML is parsed AND there is XML Parent Tags. If it isn't parsed but there's no XML Parent Tags then send to converse_fallback.

    def multi_turn(self, start_query=None):
        # Does multi-turn, that includes start_query
        pass

    def append_conversation(self, message):
        pass

    def get_conversation(self, message):
        pass

    def set_conversation(self, conversation):
        pass

# For this to work seamlessly, single-turn must also start if it should start. Not be done in another part.
