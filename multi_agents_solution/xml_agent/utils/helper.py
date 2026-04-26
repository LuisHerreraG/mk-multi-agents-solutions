import xml.etree.ElementTree as ET
import re

class XmlAgentHelper:
    @staticmethod
    def console_output_fallback(params: dict):
        role = params.get("role")
        content = params.get("content")
        color = '\033[32m'
        if role == 'helper':
            color = '\033[33m'
        elif role == 'assistant':
            color = '\033[34m'
        print(f"{color}{role}: {content}\033[0m")
    @staticmethod
    def console_input_fallback() -> dict:
        user_input = {"text": input("> ")}
        return user_input
    @staticmethod
    def headerless_output_fallback(params: dict):
        return
    @staticmethod
    def headerless_input_fallback() -> dict:
        return {}

    @staticmethod
    def resolve_callables(data):
        return {k: v() if callable(v) else v for k, v in data.items()}

    @staticmethod
    def dict_to_xml_no_root(d, indent='  ', level=0):
        """
        Convert a dictionary to a pretty-printed XML string, omitting the root tag.
        """
        xml = ''
        for key, val in d.items():
            spaces = indent * level
            if isinstance(val, dict):
                xml += f'{spaces}<{key}>\n'
                xml += XmlAgentHelper.dict_to_xml_no_root(val, indent, level + 1)
                xml += f'{spaces}</{key}>\n'
            elif isinstance(val, list):
                for item in val:
                    if isinstance(item, dict):
                        xml += f'{spaces}<{key}>\n'
                        xml += XmlAgentHelper.dict_to_xml_no_root(item, indent, level + 1)
                        xml += f'{spaces}</{key}>\n'
                    else:
                        xml += f'{spaces}<{key}>{item}</{key}>\n'
            else:
                xml += f'{spaces}<{key}>{val}</{key}>\n'
        return xml
    @staticmethod
    def xml_to_dict(elem):
        """Convert an xml.etree.ElementTree.Element to a dict."""
        d = {}
        # Add element attributes if present
        if elem.attrib:
            d.update({f"@{k}": v for k, v in elem.attrib.items()})
        # Add child elements
        children = list(elem)
        if children:
            child_dict = {}
            for child in children:
                child_data = XmlAgentHelper.xml_to_dict(child)
                if child.tag in child_dict:
                    if not isinstance(child_dict[child.tag], list):
                        child_dict[child.tag] = [child_dict[child.tag]]
                    child_dict[child.tag].append(child_data[child.tag])
                else:
                    child_dict.update(child_data)
            d[elem.tag] = child_dict
        else:
            # No children: just text (if any)
            d[elem.tag] = elem.text.strip() if elem.text and elem.text.strip() else None
        return d
    @staticmethod
    def xml_string_to_dict(xml_str):
        root = ET.fromstring(xml_str)
        return XmlAgentHelper.xml_to_dict(root)

    @staticmethod
    def extract_xml_fragments(text):
        # This regex grabs everything that looks like <something>...</something>
        pattern = re.compile(r'<([a-zA-Z0-9_:-]+)(?: [^>]*)?>.*?</\1>', re.DOTALL)
        return [m.group(0) for m in pattern.finditer(text)]

    @staticmethod
    def xml_string_to_dicts(xml_str):
        xml_fragments = XmlAgentHelper.extract_xml_fragments(xml_str)
        results = []
        for frag in xml_fragments:
            try:
                root = ET.fromstring(frag)
                results.append(XmlAgentHelper.xml_to_dict(root))
            except ET.ParseError:
                continue  # Skip any fragments that aren't valid XML
        return results

    @staticmethod
    def _parsers_to_map(special_parsers):
        """
        Accepts list[tuple[str, callable]] or dict[str, callable] or None.
        Returns dict[str, callable].
        """
        if not special_parsers:
            return {}
        if isinstance(special_parsers, dict):
            return special_parsers
        return {k: v for (k, v) in special_parsers}

    @staticmethod
    def _top_tag_name(fragment: str) -> str:
        """Return the name of the top element from a raw XML fragment string."""
        m = re.match(r'\s*<([a-zA-Z0-9_:-]+)(?: [^>]*)?>', fragment)
        return m.group(1) if m else ''

    @staticmethod
    def special_dict_to_xml_no_root(xml_str, special_parsers=None):
        """
        Like xml_string_to_dicts(), but if a top-level tag matches a key in special_parsers,
        delegate that entire fragment (raw string) to the provided callable.

        special_parsers: list[tuple[str, callable]] or dict[str, callable]
            Each callable is invoked as: parser(fragment_str) -> dict (preferred).
            If it returns a non-dict, it is wrapped as {top_tag_name: returned_value}.
            On exception, we fall back to returning {top_tag_name: fragment_str}.
        """
        parser_map = XmlAgentHelper._parsers_to_map(special_parsers)
        fragments = XmlAgentHelper.extract_xml_fragments(xml_str)
        out = []

        for frag in fragments:
            tag = XmlAgentHelper._top_tag_name(frag)
            if tag in parser_map:
                try:
                    parsed = parser_map[tag](frag)  # expects a dict shaped like normal output
                    if isinstance(parsed, dict):
                        out.append(parsed)
                    else:
                        out.append({tag: parsed})
                except Exception:
                    # As a safe fallback, keep the raw fragment under the tag
                    out.append({tag: frag})
            else:
                try:
                    root = ET.fromstring(frag)
                    out.append(XmlAgentHelper.xml_to_dict(root))
                except ET.ParseError:
                    # Skip if neither special parser nor valid XML
                    continue
        return out

if __name__ == "__main__":
    text = """```
    Here is some intro text.
    <note>
      <to>User</to>
      <from>Master</from>
      <heading>Reminder</heading>
      <body>Don't forget me!</body>
    </note>
    ```
    Some random text between.
    <msg>
      <from>Master</from>
      <body>Hello again!</body>
    </msg>
    Outro text.
    """

    dicts = XmlAgentHelper.xml_string_to_dicts(text)
    print(dicts)


'''
    @staticmethod
    def xml_to_dict(elem):
        """Convert an xml.etree.ElementTree.Element to a dict."""
        d = {}
        # Add element attributes if present
        if elem.attrib:
            d.update({f"@{k}": v for k, v in elem.attrib.items()})
        # Add child elements
        children = list(elem)
        if children:
            child_dict = {}
            for child in children:
                child_data = Helper.xml_to_dict(child)
                if child.tag in child_dict:
                    if not isinstance(child_dict[child.tag], list):
                        child_dict[child.tag] = [child_dict[child.tag]]
                    child_dict[child.tag].append(child_data[child.tag])
                else:
                    child_dict.update(child_data)
            d[elem.tag] = child_dict
        else:
            # No children: just text (if any)
            d[elem.tag] = elem.text.strip() if elem.text and elem.text.strip() else None
        return d
    @staticmethod
    def xml_string_to_dict(xml_str):
        root = ET.fromstring(xml_str)
        return Helper.xml_to_dict(root)
'''