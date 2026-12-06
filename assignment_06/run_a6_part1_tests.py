"""Run Part 1 main-program and function tests, saving their actual output."""

import builtins
import contextlib
import io
import os
import runpy
from pathlib import Path
from unittest.mock import patch


ASSIGNMENT_DIR = Path(__file__).resolve().parent
PROGRAM = ASSIGNMENT_DIR / "a6_300349204" / "a6_part1_300349204.py"
TRANSCRIPT = ASSIGNMENT_DIR / "a6_300349204" / "a6_part1_testing_300349204.txt"
REPEATED_OUTPUT_LIMIT = 2


class RepeatedOutputLimit(BaseException):
    """Interrupt a broken retry loop without being caught by the submission."""


def run_program(answers):
    """Execute the submission's top-level program with terminal-style input."""
    answers = iter(answers)
    output = io.StringIO()
    last_output = None
    repeated_output = 0
    namespace = None
    consumed_answers = 0

    def terminal_input(prompt=""):
        nonlocal last_output, repeated_output
        nonlocal consumed_answers
        try:
            answer = next(answers)
        except StopIteration as error:
            raise EOFError("test input exhausted") from error
        consumed_answers += 1
        last_output = None
        repeated_output = 0
        output.write(prompt + answer + "\n")
        return answer

    def terminal_print(*args, **kwargs):
        nonlocal last_output, repeated_output
        original_print(*args, **kwargs)
        current_output = " ".join(str(arg) for arg in args)
        if current_output == last_output:
            repeated_output += 1
        else:
            last_output = current_output
            repeated_output = 1
        if repeated_output >= REPEATED_OUTPUT_LIMIT:
            raise RepeatedOutputLimit

    original_print = builtins.print
    try:
        with patch.object(builtins, "input", side_effect=terminal_input):
            with patch.object(builtins, "print", side_effect=terminal_print):
                with patch.object(builtins, "exit", return_value=None):
                    with contextlib.redirect_stdout(output):
                        namespace = runpy.run_path(str(PROGRAM), run_name="__main__")
    except RepeatedOutputLimit:
        output.write("[Test stopped after repeated output from the program.]\n")
    except EOFError as error:
        output.write("[Test stopped: {}.]\n".format(error))
    return output.getvalue(), namespace, consumed_answers


def load_functions():
    """Load the module's functions while suppressing its one-query main run."""
    output = io.StringIO()
    answers = iter(["einstein.txt", "q"])

    def terminal_input(_prompt=""):
        return next(answers)

    with patch.object(builtins, "input", side_effect=terminal_input):
        with patch.object(builtins, "exit", return_value=None):
            with contextlib.redirect_stdout(output):
                return runpy.run_path(str(PROGRAM), run_name="__main__")


def run_function_examples(namespace):
    """Exercise the helper functions directly and return their CLI-style output."""
    output = io.StringIO()
    original_print = builtins.print

    def call_open_file(answers):
        remaining_answers = iter(answers)
        last_output = None
        repeated_output = 0

        def terminal_input(prompt=""):
            nonlocal last_output, repeated_output
            answer = next(remaining_answers)
            last_output = None
            repeated_output = 0
            output.write(prompt + answer + "\n")
            return answer

        def terminal_print(*args, **kwargs):
            nonlocal last_output, repeated_output
            original_print(*args, **kwargs)
            current_output = " ".join(str(arg) for arg in args)
            if current_output == last_output:
                repeated_output += 1
            else:
                last_output = current_output
                repeated_output = 1
            if repeated_output >= REPEATED_OUTPUT_LIMIT:
                raise RepeatedOutputLimit

        try:
            with patch.object(builtins, "input", side_effect=terminal_input):
                with patch.object(builtins, "print", side_effect=terminal_print):
                    with contextlib.redirect_stdout(output):
                        original_print(">>> f=open_file()")
                        return namespace["open_file"]()
        except RepeatedOutputLimit:
            output.write("[Test stopped after repeated output from open_file().]\n")
            return None

    source = call_open_file(["ah.txt", "einstein.txt"])
    if source is None:
        source = call_open_file(["einstein.txt"])
    if source is not None:
        with contextlib.redirect_stdout(output):
            original_print(">>> f")
            original_print(repr(source))
            original_print(">>> d=read_file(f)")
            words = namespace["read_file"](source)
            source.close()
    else:
        with (ASSIGNMENT_DIR / "einstein.txt").open(encoding="utf-8") as source:
            words = namespace["read_file"](source)
        with contextlib.redirect_stdout(output):
            original_print(">>> d=read_file(f)")

    with contextlib.redirect_stdout(output):
        original_print(">>> d")
        original_print(words)
        original_print('>>> find_coexistance(d,"      the       has")')
        original_print(namespace["find_coexistance"](words, "      the       has"))
        original_print('>>> find_coexistance(d,"     the         is ")')
        original_print(namespace["find_coexistance"](words, "     the         is "))
        original_print(">>>")

        original_print('>>> normalize_word("Can\'t")')
        original_print(namespace["normalize_word"]("Can't"))
        original_print(">>> add_word_line(d, 'sample', 8)")
        namespace["add_word_line"](words, "sample", 8)
        original_print(words["sample"])
        original_print(">>> intersect_update({1, 2, 3}, {2, 3, 4})")
        original_print(namespace["intersect_update"]({1, 2, 3}, {2, 3, 4}))
    return output.getvalue()


def main():
    sections = []
    previous_directory = Path.cwd()
    os.chdir(ASSIGNMENT_DIR)
    try:
        # Test filename retries and every Einstein search in fresh main runs.
        output, _, _ = run_program(
            ["b.txt", "grrrr", "einstein.txt", "the", "q"]
        )
        sections.append(output)
        output, _, _ = run_program(["grrrr", "einstein.txt", "the", "q"])
        sections.append(output)

        def test_queries(filename, queries):
            output, _, consumed = run_program([filename] + queries)
            sections.append(output)
            # If main() exits after one query, launch each remaining case so it
            # is still exercised instead of silently omitting it.
            for query in queries[max(0, consumed - 1):]:
                output, _, _ = run_program([filename, query])
                sections.append(output)

        einstein_queries = [
            "          the",
            "the           is",
            "true knowledge imagination",
            "bla",
            "can't",
            "",
            "?",
            "a",
            "nature",
            "THE",
            "tHe",
            "man becomes",
            "harry potter",
            "harry man",
            "man harry",
            "man one two",
            "q",
        ]
        test_queries("einstein.txt", einstein_queries)

        sections.append("\n")
        namespace = load_functions()
        sections.append(run_function_examples(namespace))

        sections.append("\n1.3 Testing with gettysburg.txt file\n")
        test_queries("gettysburg.txt", ["nation", "here dead", "It is", "4you", "Q"])

        sections.append("\n1.4 Testing with WarAndPiece.txt file\n")
        test_queries(
            "WarAndPiece.txt",
            [
                "hard life",
                "2013",
                "VIII",
                "black-eyed",
                "black-eyed wide-mouthed",
                "What's the good of denying it, my dear?",
                "q",
            ],
        )
    finally:
        os.chdir(previous_directory)

    TRANSCRIPT.write_text("".join(sections), encoding="utf-8")
    print("Wrote {}".format(TRANSCRIPT))


if __name__ == "__main__":
    main()
