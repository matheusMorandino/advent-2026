from typing import Set

from pandas.core.methods import select


class Node:
    """
    Represents a node in the register tree. Each node has a value and a set of child nodes.
    """
    def __init__(self, val: int) -> None:
        self.val = val
        self.children: Set[Node] = set()


class RegisterCommand:
    """
    Represents a command that can be executed on the register. Each command has a name, a function and parameter(s).
    The function represents the operation that the command performs on the register value, while
    parameter(s) represents the parameter(s) of the command.
    """
    def __init__(self, name: str, func, params=None) -> None:
        self.name = name
        self.func = func
        self.params = params

    def execute(self, register: int, *args) -> int:
        """
        Executes the command's function on the given register value with the provided arguments.
        """
        return self.func(register, *args)


class CommandFactory:
    """
    Factory class that returns a given RegisterCommand object based on the command code with
    name and function initialized. It maintains a dictionary of command names and their corresponding
    RegisterCommand objects, allowing for easy retrieval and execution of commands.
    """
    def __init__(self):
        self.commands = {
            '[]': RegisterCommand('[]', self._append_digit),
            '[*]': RegisterCommand('[*]', self._multiplies_register),
            '[/]': RegisterCommand('[/]', self._divides_register),
            '[->]': RegisterCommand('[->]', self._replace_digit),
            '[oct]': RegisterCommand('[oct]', self._convert_to_octal),
            '[bksp]': RegisterCommand('[bksp]', self._backspace),
        }

    def build_command(self, command_str: str) -> RegisterCommand:
        """
        Takes a string representation of a command and returns the corresponding RegisterCommand object.
        If the command is not found, it returns None. E.g. [/2] will return the RegisterCommand object for division by 2
        or [1->5] will replace all 1s with 5s.
        """
        if command_str.startswith('[') and command_str.endswith(']'):
            command_name = command_str[1:-1]
            if command_name in self.commands:
                return self.commands[command_name]
            elif '->' in command_name:
                target, replacement = map(int, command_name.split('->'))
                return RegisterCommand('[->]', self._replace_digit, (target, replacement))
            elif command_name.isdigit():
                digit = int(command_name)
                return RegisterCommand('[]', self._append_digit, (digit,))
            elif command_name.startswith('*') and command_name[1:].isdigit():
                multiplier = int(command_name[1:])
                return RegisterCommand('[*]', self._multiplies_register, (multiplier,))
            elif command_name.startswith('/') and command_name[1:].isdigit():
                divisor = int(command_name[1:])
                return RegisterCommand('[/]', self._divides_register, (divisor,))
        return None

    @staticmethod
    def _append_digit(register: int, digit: int) -> int:
        """
        Appends a digit to the end of the given value. For example, if value is 12 and digit is 3,
        the result will be 123.
        """
        return register * 10 + digit

    @staticmethod
    def _multiplies_register(register: int, multiplier: int) -> int:
        """
        Multiplies the given value by the specified multiplier.
        """
        return register * multiplier

    @staticmethod
    def _divides_register(register: int, divisor: int) -> int:
        """
        Divides the given value by the specified divisor. If the divisor is 0, it returns 0 to avoid division by zero.
        """
        if divisor == 0:
            return 0
        return register // divisor

    @staticmethod
    def _replace_digit(register: int, target: int, replacement: int) -> int:
        """
        Replaces all occurrences of the target digit in the given value with the replacement digit.
        """
        return int(str(register).replace(str(target), str(replacement)))

    @staticmethod
    def _convert_to_octal(register: int) -> int:
        """
        Converts the given value to its octal representation.
        """
        return int(oct(register)[2:])

    @staticmethod
    def _backspace(register: int) -> int:
        """
        Removes the last digit from the given value. If the value has only one digit, it returns 0.
        """
        return register // 10 if register >= 10 else 0


class RegisterTree:
    """
    Tree structure that holds the changes in values in the register. Each node is a value
    and each edge is a possible command, with the child nodes being the resulting values after executing the command.
    The root node is the initial value of the register, which is always 0.
    """
    def __init__(self):
        self.root_cmd = Node(0)

    def _build_tree(self, node: Node, commands: Set[RegisterCommand], depth: int):
        """
        Recursively builds the tree structure starting from the given node, applying each command to generate child nodes.
        """
        if depth == 0:
            return

        if self.root_cmd.children == set():

        else:
            for command in commands:
                new_value = command.func(node.val)
                child_node = Node(new_value)
                node.children.add(child_node)
                self._build_tree(child_node, commands, depth - 1)

    def print_tree(self, node: Node, level: int = 0):
        """
        Recursively prints the tree structure starting from the given node.
        """
        print(' ' * (level * 4) + f'Value: {node.val}')
        for child in node.children:
            self.print_tree(child, level + 1)
