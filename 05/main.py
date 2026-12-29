from typing import Set, List

from utils import get_input_in_folder


class Node:
    """
    Represents a node in the register tree. Each node has a value and a set of child nodes.
    """
    def __init__(self, val: int, operations: List[str] = []) -> None:
        self.val = val
        self.operations: List[str] = operations
        self.children: Set[Node] = set()


class RegisterCommand:
    """
    Represents a command that can be executed on the register. Each command has a name, a function and parameter(s).
    The function represents the operation that the command performs on the register value, while
    parameter(s) represents the parameter(s) of the command.
    """
    def __init__(self, name: str, cmd_str: str = '', func=None, params=None) -> None:
        self.name = name
        self.cmd_str = cmd_str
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
            '[oct]': RegisterCommand('[oct]', '[oct]', self._convert_to_octal),
            '[bksp]': RegisterCommand('[bksp]', '[bksp]', self._backspace),
        }

    def build_command(self, command_str: str) -> RegisterCommand:
        """
        Takes a string representation of a command and returns the corresponding RegisterCommand object.
        If the command is not found, it returns None. E.g. [/2] will return the RegisterCommand object for division by 2
        or [1->5] will replace all 1s with 5s.
        """
        if command_str.startswith('[') and command_str.endswith(']'):
            command_name = command_str[1:-1]
            if command_str in self.commands:
                return self.commands[command_str]
            elif '->' in command_name:
                target, replacement = map(int, command_name.split('->'))
                return RegisterCommand('[->]', command_str, self._replace_digit, (target, replacement))
            elif command_name.isdigit():
                digit = int(command_name)
                return RegisterCommand('[]', command_str, self._append_digit, (digit,))
            elif command_name.startswith('*') and command_name[1:].isdigit():
                multiplier = int(command_name[1:])
                return RegisterCommand('[*]', command_str, self._multiplies_register, (multiplier,))
            elif command_name.startswith('/') and command_name[1:].isdigit():
                divisor = int(command_name[1:])
                return RegisterCommand('[/]', command_str, self._divides_register, (divisor,))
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
    def __init__(self, max_length: int = 4):
        self.root = Node(0)
        self.max_length = max_length    # Max digit length of the register value

        self._built_states = set()

    def build_tree(self, node: Node, commands: Set[RegisterCommand], depth: int):
        """
        Recursively builds the tree structure starting from the given node, applying each command to generate child nodes.
        The depth parameter controls how deep the tree should be built.
        """
        state = (node.val, depth)
        if depth == 0 or state in self._built_states:
            return

        self._built_states.add(state)

        child_map = set()
        for command in commands:
            if command.params:
                new_value = command.func(node.val, *command.params)
            else:
                new_value = command.func(node.val)

            new_value = new_value if new_value // (10**self.max_length) == 0 else node.val

            if new_value in child_map:
                continue

            child_map.add(new_value)

            child_node = Node(new_value, operations=node.operations + [command.cmd_str])
            node.children.add(child_node)
            self.build_tree(child_node, commands, depth - 1)

    def process_commands(self, command_str: str) -> Set[RegisterCommand]:
        """
        Processes a string of commands and returns a set of RegisterCommand objects.
        """
        command_factory = CommandFactory()
        commands = set()
        for cmd in command_str.split(' '):
            command = command_factory.build_command(cmd)
            if command:
                commands.add(command)
        return commands

    def tree_values(self) -> Set[int]:
        """
        Recursively collects all unique values in the tree starting from the root node.
        """
        def _dfs(node: Node, depth: int) -> Set[int]:
            if depth == 0:
                return set()
            values = {node.val}
            for child in node.children:
                values.update(_dfs(child, depth - 1))
            return values

        return _dfs(self.root, float('inf'))

    def tree_sum(self) -> int:
        """
        Computes the sum of all values in the tree starting from the root node.
        """
        return sum(self.tree_values())

    def print_tree(self, node: Node, level: int = 0):
        """
        Recursively prints the tree structure starting from the given node.
        """
        print(' ' * (level * 4) + f'Value: {node.val}, Operations: {node.operations}')
        for child in node.children:
            self.print_tree(child, level + 1)


if __name__ == "__main__":
    input_data = get_input_in_folder("05")

    past_total = 0
    current_total = 1
    depth = 0
    while current_total > past_total:
        past_total = current_total
        depth += 1

        register_tree = RegisterTree()
        commands = register_tree.process_commands(input_data)

        print(">> Building tree with depth:", depth)
        register_tree.build_tree(register_tree.root, commands, depth=depth)
        current_total = register_tree.tree_sum()

        print("Sum of all values in the tree:")
        print(current_total)

