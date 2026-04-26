import os
from typing import Optional, Callable

from multi_agents_solution.llm import Llm
from string import Template

from multi_agents_solution.control_flow import EndLoop
from multi_agents_solution.xml_agent.contexts import MultiTurnAgentContext
from multi_agents_solution.xml_agent.markdown_formatter import MarkdownFormatter, DefaultToolAnswer
from multi_agents_solution.xml_agent.utils.helper import XmlAgentHelper
from multi_agents_solution.xml_agent.response import ResponseBuilder, FailureBuilder

XML_SAFE_GUARD_MAX_LOOP = 150


class XmlAgent:
    def __init__(self, llm, system_prompt, tools, context=MultiTurnAgentContext(), system_prompt_variables=None, input_parsers: Optional[dict[str, Callable]] = None, output_parsers: Optional[dict[str, Callable]] = None):
        if system_prompt_variables is None:
            system_prompt_variables = {}
        if output_parsers is None:
            output_parsers = {}
        if not isinstance(llm, Llm):
            raise TypeError("model must be a Llm instance")
        self.llm = llm
        if isinstance(system_prompt, Template):
            self.system_prompt = system_prompt
        elif isinstance(system_prompt, str):
            if os.path.isfile(system_prompt):
                with open(system_prompt, "r") as system_prompt_file:
                    system_prompt = system_prompt_file.read()
                self.system_prompt = Template(system_prompt)
            else:
                self.system_prompt = Template(system_prompt)
        self.context = context
        self.input_parsers = input_parsers
        self.output_parsers = output_parsers
        self.prompt_variables = system_prompt_variables
        self.tools = tools
        self.conversation = []

    def __call__(self, xml_prompt: dict, max_failures=5):
        user_prompt = XmlAgentHelper.dict_to_xml_no_root(xml_prompt)
        self.conversation.append({"role": "user", "content": user_prompt})
        prompt_variables = {}
        for key, value in self.prompt_variables.items():
            if callable(value):
                prompt_variables[key] = value()
            else:
                prompt_variables[key] = value
        system_prompt = self.system_prompt.substitute(prompt_variables)
        failures = 0
        safe_guard_max_loop = 0
        while failures < max_failures and safe_guard_max_loop < XML_SAFE_GUARD_MAX_LOOP: # SAFE GUARDS
            finish = True
            messages = [{"role": "system", "content": system_prompt}] + self.conversation
            answer = self.llm.generate_prompt(messages)
            self.context.output_fallback({
                "role": "assistant",
                "content": answer
            })
            self.conversation.append({"role": "assistant", "content": answer})
            safe_guard_max_loop += 1
            xml_answers = XmlAgentHelper.special_dict_to_xml_no_root(answer, self.input_parsers)
            for xml_tool in xml_answers:
                for key, value in xml_tool.items(): # Almost always just one
                    try:
                        if key == "thinking":
                            continue
                        if self.tools[key] is not None:
                            if not isinstance(finish, EndLoop):
                                finish = False
                            params = value
                            # Obtain tool answer
                            if callable(self.tools[key]):
                                tool_answer = self.tools[key](params)
                            else:
                                tool_answer = self.tools[key]
                            # Separate tool answer if it was wrapped with failure count
                            failed = None
                            if isinstance(tool_answer, tuple):
                                all_answers = tool_answer
                                tool_answer = all_answers[0]
                                failed = all_answers[1]
                            # Check if failure count
                            if failed:
                                failures += 1
                            # Check if it should stop
                            if isinstance(tool_answer, EndLoop):
                                finish = EndLoop()
                            else:
                                markdown_formatted = ''
                                if self.output_parsers and self.output_parsers.get(key):
                                    markdown_formatted = self.output_parsers[key](tool_answer)
                                else:
                                    markdown_formatted = DefaultToolAnswer.success(key, tool_answer)
                                self.context.output_fallback({
                                    "role": "tool",
                                    "content": markdown_formatted
                                })
                                self.conversation.append({"role": "user", "content": markdown_formatted})
                    except Exception as e:
                        failure_response = FailureBuilder.create(
                            {"Error Message": f"Tool execution failed for '{key}'.\nError: {str(e)}\nPlease check the tool name and parameters and try again."}
                        )
                        error_msg = failure_response[0]
                        error_markdown_formatted = ''
                        if self.output_parsers and self.output_parsers.get(key):
                            error_markdown_formatted = self.output_parsers[key](error_msg)
                        else:
                            error_markdown_formatted = DefaultToolAnswer.failure(key, error_msg)
                        self.context.output_fallback({
                            "role": "tool",
                            "content": error_markdown_formatted
                        })
                        self.conversation.append({"role": "user", "content": error_markdown_formatted})
                        failures += 1
            if finish or isinstance(finish, EndLoop):
                break
        if failures >= max_failures and safe_guard_max_loop >= XML_SAFE_GUARD_MAX_LOOP:
            assert Exception("Failed too many times.")
        return [{"role": "system", "content": system_prompt}] + self.conversation

    def append_to_conversation(self, message):
        self.conversation.append(message)

if __name__ == "__main__":
    pass
