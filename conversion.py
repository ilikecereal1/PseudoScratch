"""
Module for converting Scratch project.json or sprite.json to a pseudocode format.

This module provides functionality to parse Scratch project files and convert them
into a human-readable pseudocode format with indentation and formatting.
"""

import json as json_module
from typing import Any, TypeAlias
from blockinfo import get_structure_from_opcode, get_type_from_opcode

# Type aliases for Scratch data structures
Block: TypeAlias = dict[str, Any]
BlockDict: TypeAlias = dict[str, Block]
VariableDict: TypeAlias = dict[str, list[Any]]
ListDict: TypeAlias = dict[str, list[Any]]


class ConversionToScratchScript:
    """
    Converts Scratch project JSON structures to a formatted pseudocode representation.

    This class takes project.json (either as a string or dict) and converts
    it into a readable pseudocode format with indentation and block organization.
    """

    def __init__(self, project_json: str | dict):
        """
        Initialize the converter with project.json (or sprite.json).

        Args:
            project_json: Either a JSON string or a dict representing project.json (or sprite.json).
        """
        if isinstance(project_json, str):
            self.project_json = json_module.loads(project_json)
        else:
            self.project_json = project_json

    def convert(self) -> str:
        """
        Convert the entire Scratch project.json to a pseudocode format.

        Returns:
            str: The formatted pseudocode representation of all sprites in the project.
        """
        lines = ""
        for sprite_json in self.project_json["targets"]:
            # blocks = sprite_json["blocks"]
            # for block in blocks.values():
            #    print(block["opcode"], block["inputs"], block["fields"])
            lines += self.convert_sprite(sprite_json) + "\n"
        return lines

    def convert_sprite(self, sprite: Block | None = None) -> str:
        """
        Convert a single sprite to a formatted pseudocode.

        Args:
            sprite: The sprite JSON object to convert. If None, uses the provided project_json variable.

        Returns:
            str: The formatted pseudocode for the sprite.
        """
        if sprite is None:
            sprite = self.project_json
        lines: str = sprite["name"] + "\n"
        blocks: BlockDict = sprite["blocks"]
        variables: VariableDict = sprite["variables"]
        lists: ListDict = sprite["lists"]
        for block in blocks.values():
            if block["parent"] is None:
                lines += (
                    self.depth_indenter(1)
                    + self.get_formatted_block_string(block, blocks, variables, lists)
                    + ":\n"
                )
                lines += self.depth_search(block, blocks, variables, lists, 2) + "\n"
        return lines

    def depth_search(
        self,
        block: Block | None,
        blocks: BlockDict,
        variables: VariableDict,
        lists: ListDict,
        depth: int,
    ) -> str:
        """
        Recursively search and format blocks at increasing depth levels.

        Args:
            block: The current block to process.
            blocks: Dictionary of all blocks in the sprite.
            variables: Dictionary of all variables in the sprite.
            lists: Dictionary of all lists in the sprite.
            depth: Current indent level.

        Returns:
            str: The formatted script lines for this block and its children.
        """
        depth_lines = ""
        current_block = block
        while current_block:
            match self.get_type_from_block(current_block):
                case "c":
                    depth_lines += (
                        self.depth_indenter(depth)
                        + self.get_formatted_block_string(
                            current_block, blocks, variables, lists
                        )
                        + ":\n"
                    )
                    try:
                        depth_lines += (
                            self.depth_search(
                                blocks[current_block["inputs"]["SUBSTACK"][1]],
                                blocks,
                                variables,
                                lists,
                                depth + 1,
                            )
                            + "\n"
                        )
                    except KeyError:
                        depth_lines += "\n"
                case "c2":
                    depth_lines += (
                        self.depth_indenter(depth)
                        + self.get_formatted_block_string(
                            current_block, blocks, variables, lists
                        )
                        + ":\n"
                    )
                    try:
                        depth_lines += (
                            self.depth_search(
                                blocks[current_block["inputs"]["SUBSTACK"][1]],
                                blocks,
                                variables,
                                lists,
                                depth + 1,
                            )
                            + "\n"
                        )
                    except KeyError:
                        depth_lines += "\n"
                    depth_lines += self.depth_indenter(depth) + "else:\n"
                    try:
                        depth_lines += (
                            self.depth_search(
                                blocks[current_block["inputs"]["SUBSTACK2"][1]],
                                blocks,
                                variables,
                                lists,
                                depth + 1,
                            )
                            + "\n"
                        )
                    except KeyError:
                        depth_lines += "\n"
                case (
                    "stack"
                    | "reporter"
                    | "boolean"
                    | "special_stack"
                    | "special_reporter"
                    | "special_boolean"
                ):
                    depth_lines += (
                        self.depth_indenter(depth)
                        + self.get_formatted_block_string(
                            current_block, blocks, variables, lists
                        )
                        + "\n"
                    )
                case "hat" | "special_hat":
                    pass
                case _:
                    print(
                        "warning: no type for ", self.get_type_from_block(current_block)
                    )
            next_id = current_block["next"]
            current_block = blocks[next_id] if next_id else None
        return depth_lines

    def depth_indenter(self, indent: int, multi: int = 2) -> str:
        """
        Generate indentation string for a given depth level.

        Args:
            indent: The depth level.
            multi: The number of spaces per indent level (default: 2).

        Returns:
            str: A string of spaces with the indent level.
        """
        return " " * multi * indent

    def get_formatted_block_string(
        self, block: Block, blocks: BlockDict, variables: VariableDict, lists: ListDict
    ) -> str:
        """
        Convert a block into a formatted string representation.

        Args:
            block: The block to format.
            blocks: Dictionary of all blocks in the sprite.
            variables: Dictionary of all variables in the sprite.
            lists: Dictionary of all lists in the sprite.

        Returns:
            str: The formatted string representation of the block.
        """
        structure = get_structure_from_opcode(block["opcode"])
        match self.get_type_from_block(block):
            case "special_hat":
                args = json_module.loads(
                    blocks[block["inputs"]["custom_block"][1]]["mutation"][
                        "argumentnames"
                    ]
                )
                return (
                    'def "'
                    + (
                        blocks[block["inputs"]["custom_block"][1]]["mutation"][
                            "proccode"
                        ]
                        if len(args) == 0
                        else blocks[block["inputs"]["custom_block"][1]]["mutation"][
                            "proccode"
                        ].replace("%b", "%s")
                        % tuple(args)
                    )
                    + '"'
                )
            case "special_stack":
                args = json_module.loads(block["mutation"]["argumentids"])
                arg_values = []
                for arg in args:
                    arg_values.append(
                        self.get_input(block, blocks, variables, lists, arg)
                    )
                return self.get_mutation(block, "proccode").replace("%b", "%s") % tuple(
                    arg_values
                )
            case _:
                pass
        block_string = ""
        for part in structure:
            # try:
            match part["type"]:
                case "label":
                    block_string += part["value"]
                case "input":
                    block_string += self.get_input(
                        block, blocks, variables, lists, part["id"]
                    )
                case "field":
                    block_string += self.get_field(block, part["id"])
                case "mutation":
                    block_string += self.get_mutation(block, part["id"])
                case _:
                    print(
                        "Warning: structure of block did not include known type.\nDetails:\nBlock:",
                        block,
                        "Part:",
                        part,
                        sep="\n",
                    )
        # except KeyError:
        #    block_string += "(blank)"
        return block_string

    def get_input(
        self,
        block: Block,
        blocks: BlockDict,
        variables: VariableDict,
        lists: ListDict,
        identifier: str,
    ) -> str:
        """
        Extracts and formats an input from a block.

        Args:
            block: The block containing the input.
            blocks: Dictionary of all blocks in the sprite.
            variables: Dictionary of all variables in the sprite.
            lists: Dictionary of all lists in the sprite.
            identifier: The input identifier to extract.

        Returns:
            str: The string representation of the input value.
        """
        try:
            block_input = block["inputs"][identifier]
            match block_input[0]:
                case 1:
                    return str(block_input[1][1])
                case 2:
                    return str(
                        self.reporter_search(
                            blocks[block_input[1]], blocks, variables, lists
                        )
                    )
                case 3:
                    if len(block_input) == 3:
                        if isinstance(block_input[1], list):
                            # print(block_input[1][1])
                            return block_input[1][1]
                        else:
                            return str(
                                self.reporter_search(
                                    blocks[block_input[1]], blocks, variables, lists
                                )
                            )
                    return ""
                    # return "hidden " + str(block["inputs"][id][1][1])
                case _:
                    return "error"
        except KeyError:
            return "(none)"

    def get_field(self, block: Block, identifier: str) -> str:
        """
        Extract a field value from a block.

        Args:
            block: The block containing the field.
            identifier: The field identifier to extract.

        Returns:
            str: The quoted string value of the field.
        """
        field_input = block["fields"][identifier]
        return '"' + str(field_input[0]) + '"'

    def get_mutation(self, block: Block, identifier: str) -> str:
        """
        Extract a mutation value from a block.

        Args:
            block: The block containing the mutation.
            identifier: The mutation identifier to extract.

        Returns:
            str: The string value of the mutation.
        """
        return str(block["mutation"][identifier])  # .replace("%b", "%s")

    def reporter_search(
        self, block: Block, blocks: BlockDict, variables: VariableDict, lists: ListDict
    ) -> str:
        """
        Format a reporter or boolean block and wrap it appropriately.

        Args:
            block: The block to format.
            blocks: Dictionary of all blocks in the sprite.
            variables: Dictionary of all variables in the sprite.
            lists: Dictionary of all lists in the sprite.

        Returns:
            str: The formatted block, wrapped in brackets "()" for booleans or parentheses "{}" for reporters.
        """
        match self.get_type_from_block(block):
            case "boolean":
                return (
                    "["
                    + self.get_formatted_block_string(block, blocks, variables, lists)
                    + "]"
                )
            case "reporter":
                return (
                    "("
                    + self.get_formatted_block_string(block, blocks, variables, lists)
                    + ")"
                )
            case _:
                return self.get_formatted_block_string(block, blocks, variables, lists)

    def get_type_from_block(self, block: Block) -> str:
        """
        Get the type of a block based on its opcode.

        Args:
            block: The block to check.

        Returns:
            str: The block type (e.g., 'hat', 'stack', 'reporter', 'boolean').
        """
        return get_type_from_opcode(block["opcode"])

    def get_variable_name(self, variables: VariableDict, identifier: str) -> str:
        """
        Get the name of a variable by its identifier.

        Args:
            variables: Dictionary of all variables.
            identifier: The variable identifier.

        Returns:
            str: The variable name.
        """
        return variables[identifier][0]

    def get_list_name(self, lists: ListDict, identifier: str) -> str:
        """
        Get the name of a list by its identifier.

        Args:
            lists: Dictionary of all lists.
            identifier: The list identifier.

        Returns:
            str: The list name.
        """
        return lists[identifier][0]
