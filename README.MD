# PseudoScratch

A small python program to convert Scratch projects into pseudocode.

## Prerequisites

1. Python >= 3.10

## Getting Started

1.  Clone or download the repository
    ```bash
    git clone https://github.com/ilikecereal1/PseudoScratch.git
    ```
2.  Run main.py and follow the usage instructions

    ```bash
    python3 ./main.py
    ```

    > [!TIP]
    > If `python3` doesn't work, try using `python` instead

## Usage

```
-h, --help           Show this help
-j, --json           Open a project.json file (default)
-J, --sprite-json    Open a sprite.json file
-s, --sb3            Open a sb3 file (incompatible with -I)
-e, --extract        Extracts the project.json from an sb3 file
-o, --output <file>  Outputs to a file location
-i, --input <file>   Input file location
-I, --input-json     Input the json directly (in a text prompt)
```

### Examples

Convert `Project.sb3` file to pseudocode and output it to the console:

```bash
python3 ./main.py -s -i Project.sb3
```

> [!TIP]  
> File names with spaces should be wrapped in quotes.

Convert `sprite.json` file to pseudocode and output it to `sprite_output.txt`:

```bash
python3 ./main.py -J -i sprite.json -o sprite_output.txt
```

Convert `Project.sb3` file to pseudocode and output it to `output.txt`:

```bash
python3 ./main.py -s -i Project.sb3 -o output.txt
```

Convert `project.json` file to pseudocode and output it to `output.txt`:

```bash
python3 ./main.py -j -i project.json -o output.txt
```

Extract `project.json` file from `Very important project.sb3` and output it to `Secret project.json`:

```bash
python3 ./main.py -e -i "Very important project.sb3" -o "Secret project.json"
```

Convert `CUBES.sb3` file in the directory examples to pseudocode and output it to `example output.txt`:

```bash
python3 ./main.py -s -i examples/CUBES.sb3 -o "example output.txt"
```

### Credits

Credit to griffpatch for his project [CUBES](https://scratch.mit.edu/projects/948573479/) as an example, licenced under the CC BY-SA 2.0.
