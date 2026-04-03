"""Scratch Project Parser"""

from sys import argv
from conversion import ConversionToScratchScript

# Parse command line arguments
arguments = argv[1:]

HELP_STRINGS = {
    "h": {"alt": "help", "details": "Show this help"},
    "j": {"alt": "json", "details": "Open a project.json file (default)"},
    "J": {"alt": "sprite-json", "details": "Open a sprite.json file"},
    "s": {"alt": "sb3", "details": "Open a sb3 file (incompatible with -I)"},
    "e": {"alt": "extract", "details": "Extracts the project.json from an sb3 file"},
    "o": {
        "alt": "output",
        "details": "Outputs to a file location",
        "inputs": " <file>",
    },
    "i": {"alt": "input", "details": "Input file location", "inputs": " <file>"},
    "I": {
        "alt": "input-json",
        "details": "Input the json directly (in a text prompt)",
    },
}


def get_help(item: str = "") -> str:
    """Get the help string for an item."""
    if item:
        return "(TBA)"

    text = "PseudoScratch converter\nUsage:\n"
    for help_command, details in HELP_STRINGS.items():
        alt = details["alt"]
        inputs = details.get("inputs", "")
        description = details["details"]
        text += f"-{help_command}, --{alt + inputs:<15}{description}\n"
    return text[:-1]


def parse_arguments(args: list[str]) -> dict:
    """Parse command-line arguments into options dictionary."""
    options: dict[str, str | bool | None] = {"type": "json"}

    i = 0
    while i < len(args):
        arg = args[i]
        if arg in ["-h", "--help"]:
            print(get_help())
            exit(0)
        elif arg in ["-j", "--json"]:
            options["type"] = "json"
        elif arg in ["-J", "--sprite-json"]:
            options["type"] = "sprite-json"
        elif arg in ["-s", "--sb3"]:
            options["type"] = "sb3"
        elif arg in ["-S", "--scratchscript"]:
            options["type"] = "scratchscript"
        elif arg in ["-e", "--extract"]:
            options["type"] = "extract"
        elif arg in ["-o", "--output"]:
            options["output"] = args[i + 1] if i + 1 < len(args) else None
            i += 1
        elif arg in ["-i", "--input"]:
            options["input"] = args[i + 1] if i + 1 < len(args) else None
            i += 1
        elif arg in ["-I", "--input-json"]:
            options["input_json"] = True
        i += 1

    return options


def get_json_from_input() -> str:
    """Get JSON input from user via stdin."""
    print("Enter JSON (press Enter twice when done):")
    lines: list[str] = []
    while True:
        line = input()
        if line == "":
            if lines and lines[-1] == "":
                break
            lines.append(line)
        else:
            lines.append(line)
    return "\n".join(lines[:-1])


def load_project_json(file_path: str) -> str:
    """Load project JSON from file."""
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def extract_from_sb3(file_path: str) -> str:
    """Extract and return project JSON from an sb3 file."""
    from extractor import Sb3ProjectExtractor

    with Sb3ProjectExtractor(file_path) as extractor:
        return extractor.get_project_json()


def save_output(content: str | dict, output_path: str) -> None:
    """Save content to an output file."""
    with open(output_path, "w", encoding="utf-8") as f:
        if isinstance(content, dict):
            import json

            json.dump(content, f)
        else:
            f.write(content)
    print(f"Output written to {output_path}")


def main() -> None:
    """Main entry point."""
    if not arguments:
        print(get_help())
        return

    options = parse_arguments(arguments)

    # Load project JSON based on input type
    if options.get("input_json"):
        json_str = get_json_from_input()
    elif options.get("input"):
        if options["type"] == "sb3" or options["type"] == "extract":
            json_str = extract_from_sb3(options["input"])
        else:
            json_str = load_project_json(options["input"])
    else:
        print(get_help())
        return

    # Handle extract operation
    if options["type"] == "extract":
        if options.get("output"):
            save_output(json_str, options["output"])
        else:
            print(json_str)
        return

    # Convert to ScratchScript
    converter = ConversionToScratchScript(json_str)

    if options["type"] == "sprite-json":
        conversion = converter.convert_sprite()
    else:
        conversion = converter.convert()

    # Output result
    if options.get("output"):
        save_output(conversion, options["output"])
    else:
        print(conversion)


if __name__ == "__main__":
    main()
