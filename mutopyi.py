import re


def check_bracket_string(input_string: str):
    """
    Checks if a string starts and ends with square brackets and returns the string inside the brackets.

    Args:
      input_string: The string to check.

    Returns:
      "list[value]" if the string starts and ends with square brackets.
      Otherwise, returns None.
    """
    if input_string.startswith('[') and input_string.endswith(']'):
        value = input_string[1:-1]
        return "list[" + value + "]"

    if input_string.endswith("[]"):
        return f"list[{input_string[:-2]}]"

    return "None"


def process_arg(arg: str):
    mapping = {
        "int": "int",
        "string": "str",
        "float": "float",
        "bool": "bool",
        "void": "None",
        "nil": "None",
    }
    spam = arg.lstrip().rstrip()
    foo = spam.split(" ")
    # print(f"{spam=}")
    # print(f"{foo=}")
    total = len(foo)
    if total == 2:
        type_ = mapping.get(foo[0]) or foo[0]
        egg = f"{foo[1]}: {type_}"
        # print(f"{egg=}")
        return egg
    if total == 4 and "=" in foo:
        type1 = mapping.get(foo[0]) or foo[0]
        type2 = mapping.get(foo[-1]) or foo[-1]
        egg = f"{foo[1]}: {type1} = {type2}"
        return egg
    if total == 6 and "=" in foo:
        type1 = mapping.get(foo[0]) or foo[0]
        type2 = mapping.get(foo[2]) or foo[2]
        type3 = mapping.get(foo[-1]) or foo[-1]

        arg1 = foo[1].replace(",", "")

        egg = f"{arg1}: {type1}, {foo[3]}: {type2} = {type3}"
        return egg

    # print(f"{foo=}")
    return spam


def generate_python_stubs(mu_filepath):
    """
    Generates Python stubs based on a .mu file format,
    specifically handling function definitions like:
    \: sourceGeometry ((vector float[2])[]; string name)
    """
    try:
        with open(mu_filepath, 'r') as f:
            mu_code = f.readlines()
    except FileNotFoundError:
        return f"Error: File not found at {mu_filepath}"
    except Exception as e:
        return f"Error reading file: {e}"

    python_stubs = ""
    for line in mu_code:
        line = line.strip()
        if line and not line.startswith("#"):
            if line.startswith(r"\:"):
                # parts = line[1:].split("(")
                func_name = re.search(r'\\: (\w+)', line)
                if func_name:
                    func_name = func_name.group(1)
                else:
                    func_name = ""

                parentheses_match = re.search(r'\((.+)\)', line)
                if parentheses_match:
                    parentheses_content = parentheses_match.group(0)
                else:
                    parentheses_content = ""

                parentheses = parentheses_content[1:-1]

                args = parentheses.split(";")
                # print(f"{args=}")
                foo = ""
                arg = ""
                if args:
                    ret = args[0]
                    foo = check_bracket_string(ret)
                    # print(f"{foo=}")
                    try:
                        arg = args[1]
                        # print(f"{arg=}")
                        arg = process_arg(arg)
                    except IndexError:
                        pass

                python_stubs = f"def {func_name}({arg}) -> {foo}: ..."
                print(python_stubs)

    return python_stubs


# Example Usage (for testing - remove before deploying)
if __name__ == '__main__':
    # Create a dummy .mu file for testing
    stubs = generate_python_stubs("extra_commands.mu")
    # print(stubs)
