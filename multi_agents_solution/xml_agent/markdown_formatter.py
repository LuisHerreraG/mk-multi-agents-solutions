from typing import List

class MarkdownFormatter:
    @staticmethod
    def from_dict(elements: dict):
        groups = []
        for key in elements:
            groups.append(f"# {key}\n{elements[key]}")
        return "\n\n".join(groups)

class XmlFormatter:
    @staticmethod
    def from_dict(d: dict, indent='  ', level=0):
        xml = ''
        for key, val in d.items():
            spaces = indent * level
            if isinstance(val, dict):
                xml += f'{spaces}<{key}>\n'
                xml += XmlFormatter.from_dict(val, indent, level + 1)
                xml += f'{spaces}</{key}>\n'
            elif isinstance(val, list):
                for item in val:
                    if isinstance(item, dict):
                        xml += f'{spaces}<{key}>\n'
                        xml += XmlFormatter.from_dict(item, indent, level + 1)
                        xml += f'{spaces}</{key}>\n'
                    else:
                        xml += f'{spaces}<{key}>{item}</{key}>\n'
            else:
                xml += f'{spaces}<{key}>{val}</{key}>\n'
        return xml

class DefaultToolAnswer:
    @staticmethod
    def success(tool_key: str, elements: dict):
        header = f"[{tool_key}] Result:"
        return f"{header}\n\n{MarkdownFormatter.from_dict(elements)}"
    @staticmethod
    def failure(tool_key: str, elements: dict):
        header = f"Error in tool '{tool_key}':"
        return f"{header}\n{MarkdownFormatter.from_dict(elements)}"

if __name__ == "__main__":
    env = XmlFormatter.from_dict({
        "FUCK": "Hello",
        "YOU": "Okay"
    })
    print(env)