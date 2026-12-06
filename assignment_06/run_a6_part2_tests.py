"""Replay the Part 2 interactive test transcript and save the actual output."""

import code
import contextlib
import io
import runpy
from pathlib import Path


ASSIGNMENT_DIR = Path(__file__).resolve().parent
SUBMISSION = ASSIGNMENT_DIR / "a6_300349204" / "a6_part2_300349204.py"
GIVEN_TRANSCRIPT = ASSIGNMENT_DIR / "a6_part2_testing_given.txt"
OUTPUT_TRANSCRIPT = ASSIGNMENT_DIR / "a6_300349204" / "a6_part2_testing_300349204.txt"
RESTART_MARKER = "RESTART"


def new_console(base_namespace):
    """Create an interactive console with a fresh Part 2 namespace."""
    return code.InteractiveConsole(locals=dict(base_namespace))


def replay_transcript():
    """Execute every test command and return the resulting console transcript."""
    base_namespace = runpy.run_path(str(SUBMISSION), run_name="a6_part2_testing")
    console = new_console(base_namespace)
    output = io.StringIO()
    previous_command = ""

    with GIVEN_TRANSCRIPT.open(encoding="utf-8") as transcript:
        for line in transcript:
            if not line.startswith(">>>"):
                continue

            command = line[3:].rstrip("\r\n")
            if RESTART_MARKER in command:
                output.write(line)
                console = new_console(base_namespace)
                previous_command = ""
                continue

            # In the provided transcript this expected result was accidentally
            # prefixed with a prompt; evaluating r5 == r6 already displays it.
            if command.strip() == "False" and previous_command.strip() == "r5 == r6":
                continue

            output.write(line)
            if command.strip():
                stdout = io.StringIO()
                stderr = io.StringIO()
                with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(
                    stderr
                ):
                    try:
                        console.push(command.strip())
                    except SystemExit:
                        output.write("[Test stopped because the submission called exit().]\n")
                output.write(stdout.getvalue())
                output.write(stderr.getvalue())
                previous_command = command

    return output.getvalue()


def main():
    OUTPUT_TRANSCRIPT.write_text(replay_transcript(), encoding="utf-8")
    print("Wrote {}".format(OUTPUT_TRANSCRIPT))


if __name__ == "__main__":
    main()
