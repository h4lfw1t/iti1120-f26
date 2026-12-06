"""Unit tests for Assignment 06.

Run from the repository root with ``python -m unittest discover -s assignment_06``.
The assignment starter files are incomplete, so tests for unimplemented methods
will fail until those methods have been written.
"""

import ast
import builtins
import contextlib
import importlib.util
import inspect
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ASSIGNMENT_DIR = Path(__file__).parent
SUBMISSION_DIR = ASSIGNMENT_DIR / "a6_300349204"


def load_module(module_name, module_path, inputs=()):
    """Load an assignment file, supplying input for any top-level driver."""
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    if spec is None or spec.loader is None:
        raise ImportError("Cannot load assignment module at {}".format(module_path))
    module = importlib.util.module_from_spec(spec)
    input_values = iter(inputs)
    with patch.object(builtins, "input", side_effect=lambda _="": next(input_values)):
        with contextlib.redirect_stdout(io.StringIO()):
            try:
                spec.loader.exec_module(module)
            except SystemExit as error:
                # Part 1 calls exit() when its interactive driver receives "q".
                if error.code not in (None, 0):
                    raise
    return module


part1 = load_module(
    "a6_part1_submission",
    SUBMISSION_DIR / "a6_part1_300349204.py",
    [str(ASSIGNMENT_DIR / "einstein.txt"), "q"],
)
part2 = load_module(
    "a6_part2_submission",
    SUBMISSION_DIR / "a6_part2_300349204.py",
)


class TestPart1(unittest.TestCase):
    def test_read_file_normalizes_words_and_tracks_one_based_lines(self):
        source = io.StringIO(
            "Can't stop first-born, and re-enter! stop\n"
            "cant stop 2nd x z\n"
            "\n"
            "A punctuation-only line: !!!\n"
        )

        words_by_line = part1.read_file(source)

        self.assertEqual(
            words_by_line,
            {
                "cant": {1, 2},
                "stop": {1, 2},
                "firstborn": {1},
                "and": {1},
                "reenter": {1},
                "nd": {2},
                "punctuationonly": {4},
                "line": {4},
            },
        )

    def test_read_file_matches_einstein_transcript_examples(self):
        with (ASSIGNMENT_DIR / "einstein.txt").open(encoding="utf-8") as source:
            words_by_line = part1.read_file(source)

        self.assertEqual(words_by_line["the"], {3, 4, 7})
        self.assertEqual(words_by_line["is"], {3, 7})
        self.assertEqual(words_by_line["cant"], {6})
        self.assertNotIn("a", words_by_line)

    def test_find_coexistance_intersects_all_query_words_in_sorted_order(self):
        index = {
            "alpha": {9, 2, 4},
            "beta": {4, 9},
            "gamma": {9, 7, 4},
        }

        self.assertEqual(part1.find_coexistance(index, " alpha   beta\tgamma "), [4, 9])
        self.assertEqual(part1.find_coexistance(index, "beta"), [4, 9])

    def test_find_coexistance_handles_unknown_and_noncoexisting_words(self):
        index = {"alpha": {1, 2}, "beta": {3, 4}}

        self.assertEqual(part1.find_coexistance(index, "alpha beta"), [])
        for query in ("missing", "alpha missing"):
            with self.subTest(query=query), self.assertRaisesRegex(
                ValueError, "not in the file"
            ):
                part1.find_coexistance(index, query)

    def test_find_coexistance_empty_query_raises_value_error(self):
        with self.assertRaisesRegex(ValueError, "Word '' not in the file"):
            part1.find_coexistance({"alpha": {1}}, " \t ")

    def test_open_file_retries_after_a_missing_path(self):
        with tempfile.TemporaryDirectory() as directory:
            filename = Path(directory) / "readable.txt"
            filename.write_text("test contents\n", encoding="utf-8")
            output = io.StringIO()
            with patch.object(
                builtins,
                "input",
                side_effect=["missing-file.txt", str(filename)],
            ), contextlib.redirect_stdout(output):
                source = part1.open_file()

            if source is None:
                self.fail("open_file() did not return a readable file")
            try:
                self.assertEqual(source.read(), "test contents\n")
            finally:
                source.close()
            self.assertIn("There is no file with that name", output.getvalue())


class TestPoint(unittest.TestCase):
    def test_default_and_explicit_coordinates(self):
        self.assertEqual(part2.Point().get(), (0, 0))
        self.assertEqual(part2.Point(2.5, -4).get(), (2.5, -4))

    def test_setters_and_move_change_coordinates(self):
        point = part2.Point(1, 2)

        point.setx(5)
        point.sety(-3)
        point.move(2, 4)

        self.assertEqual(point.get(), (7, 1))

    def test_equality_and_string_representations(self):
        point = part2.Point(2, 3)

        self.assertEqual(point, part2.Point(2, 3))
        self.assertNotEqual(point, part2.Point(2, 4))
        self.assertEqual(repr(point), "Point(2,3)")
        self.assertEqual(str(point), "Point(2,3)")


class TestRectangle(unittest.TestCase):
    def rectangle(self, x1=0, y1=0, x2=2, y2=3, color="blue"):
        return part2.Rectangle(
            part2.Point(x1, y1), part2.Point(x2, y2), color
        )

    def test_accessors_color_reset_and_representations(self):
        rectangle = self.rectangle(0, 0, 1, 1, "red")

        self.assertEqual(rectangle.get_bottom_left(), part2.Point(0, 0))
        self.assertEqual(rectangle.get_top_right(), part2.Point(1, 1))
        self.assertEqual(rectangle.get_color(), "red")
        self.assertEqual(
            repr(rectangle), "Rectangle(Point(0,0),Point(1,1),'red')"
        )

        rectangle.reset_color("blue")

        self.assertEqual(rectangle.get_color(), "blue")
        self.assertEqual(
            str(rectangle), "I am a blue rectangle with bottom left corner at "
            "(0, 0) and top right corner at (1, 1)."
        )

    def test_area_perimeter_and_move(self):
        rectangle = self.rectangle(1, 1, 2, 5)

        self.assertEqual(rectangle.get_area(), 4)
        self.assertEqual(rectangle.get_perimeter(), 10)

        rectangle.move(2, 3)

        self.assertEqual(rectangle.get_bottom_left().get(), (3, 4))
        self.assertEqual(rectangle.get_top_right().get(), (4, 8))

    def test_equality_includes_geometry_and_color(self):
        rectangle = self.rectangle(1, 1, 2, 2, "blue")

        self.assertEqual(rectangle, self.rectangle(1, 1, 2, 2, "blue"))
        self.assertNotEqual(rectangle, self.rectangle(1, 1, 2, 3, "blue"))
        self.assertNotEqual(rectangle, self.rectangle(1, 1, 2, 2, "red"))

    def test_repr_can_reconstruct_an_equal_distinct_rectangle(self):
        rectangle = self.rectangle(2, 3, 5, 7, "green")

        reconstructed = eval(
            repr(rectangle),
            {"Point": part2.Point, "Rectangle": part2.Rectangle},
        )

        self.assertEqual(reconstructed, rectangle)
        self.assertIsNot(reconstructed, rectangle)

    def test_contains_interior_edges_corners_and_outside_points(self):
        rectangle = self.rectangle(1, 1, 2, 5)

        self.assertTrue(rectangle.contains(1.5, 2))
        self.assertTrue(rectangle.contains(1, 1))
        self.assertTrue(rectangle.contains(2, 5))
        self.assertFalse(rectangle.contains(0.99, 2))
        self.assertFalse(rectangle.contains(1.5, 5.01))

    def test_intersects_for_overlap_contact_and_separation(self):
        rectangle = self.rectangle(0, 0, 2, 2)

        self.assertTrue(rectangle.intersects(self.rectangle(1, 1, 3, 3)))
        self.assertTrue(rectangle.intersects(self.rectangle(2, 2, 4, 4)))
        self.assertTrue(rectangle.intersects(self.rectangle(2, 0, 4, 2)))
        self.assertFalse(rectangle.intersects(self.rectangle(2.01, 0, 4, 2)))


class TestCanvas(unittest.TestCase):
    def rectangle(self, x1, y1, x2, y2, color="blue"):
        return part2.Rectangle(
            part2.Point(x1, y1), part2.Point(x2, y2), color
        )

    def test_empty_canvas_length_representation_and_aggregates(self):
        canvas = part2.Canvas()

        self.assertEqual(len(canvas), 0)
        self.assertEqual(repr(canvas), "Canvas([])")
        self.assertEqual(canvas.count_same_color("blue"), 0)
        self.assertEqual(canvas.total_perimeter(), 0)

    def test_add_rectangles_length_color_counts_and_representation(self):
        canvas = part2.Canvas()
        blue = self.rectangle(1, 1, 2, 2, "blue")
        red = self.rectangle(1.5, 0, 1.7, 3, "red")

        canvas.add_one_rectangle(blue)
        canvas.add_one_rectangle(red)

        self.assertEqual(len(canvas), 2)
        self.assertEqual(canvas.count_same_color("blue"), 1)
        self.assertEqual(canvas.count_same_color("red"), 1)
        self.assertEqual(canvas.count_same_color("purple"), 0)
        self.assertEqual(repr(canvas), "Canvas([{}, {}])".format(repr(blue), repr(red)))

    def test_total_perimeter_uses_all_rectangles(self):
        canvas = part2.Canvas()
        rectangles = [
            self.rectangle(1, 1, 2, 2),
            self.rectangle(1, 1, 4, 4),
            self.rectangle(-2, -2, -1, -1),
        ]
        for rectangle in rectangles:
            canvas.add_one_rectangle(rectangle)

        self.assertEqual(canvas.total_perimeter(), 20)

    def test_min_enclosing_rectangle_covers_all_canvas_rectangles(self):
        canvas = part2.Canvas()
        canvas.add_one_rectangle(self.rectangle(1, 1, 2, 2))
        canvas.add_one_rectangle(self.rectangle(1, 1, 4, 4))
        canvas.add_one_rectangle(self.rectangle(-2, -2, -1, -1))
        canvas.add_one_rectangle(self.rectangle(0, -100, 1, 100, "yellow"))

        enclosing = canvas.min_enclosing_rectangle()

        self.assertIsInstance(enclosing, part2.Rectangle)
        self.assertEqual(enclosing.get_bottom_left().get(), (-2, -100))
        self.assertEqual(enclosing.get_top_right().get(), (4, 100))

    def test_common_point_for_overlap_and_transcript_cross_configuration(self):
        overlapping = part2.Canvas()
        overlapping.add_one_rectangle(self.rectangle(0, 0, 2, 2))
        overlapping.add_one_rectangle(self.rectangle(1, 1, 3, 3))
        self.assertTrue(overlapping.common_point())

        cross = part2.Canvas()
        for coordinates in [
            (-2, -2, -1, 2),
            (-2, -2, 2, -1),
            (1, -2, 2, 2),
            (-2, 1, 2, 2),
        ]:
            cross.add_one_rectangle(self.rectangle(*coordinates))
        self.assertFalse(cross.common_point())

    def test_single_rectangle_canvas_has_a_common_point(self):
        canvas = part2.Canvas()
        canvas.add_one_rectangle(self.rectangle(-1, -1, 1, 1))

        self.assertTrue(canvas.common_point())


PART3_PATH = SUBMISSION_DIR / "a6_part3_300349204.py"


@unittest.skipUnless(
    PART3_PATH.is_file(),
    "Part 3 starter module is absent; these tests run when it is added.",
)
class TestPart3(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.module = load_module("a6_part3_submission", PART3_PATH)

    def test_digit_sum_base_cases_and_multi_digit_values(self):
        for number, expected in [(0, 0), (7, 7), (10, 1), (69701, 23), (99999, 45)]:
            with self.subTest(number=number):
                self.assertEqual(self.module.digit_sum(number), expected)

    def test_digital_root_reduces_until_one_digit_remains(self):
        for number, expected in [
            (0, 0),
            (7, 7),
            (10, 1),
            (1969, 7),
            (99999, 9),
        ]:
            with self.subTest(number=number):
                self.assertEqual(self.module.digital_root(number), expected)

    def test_digital_root_uses_digit_sum(self):
        with patch.object(
            self.module, "digit_sum", wraps=self.module.digit_sum
        ) as digit_sum:
            self.assertEqual(self.module.digital_root(1969), 7)

        self.assertGreater(digit_sum.call_count, 0)

    def test_recursive_functions_use_recursion_without_loops(self):
        for name in ("digit_sum", "digital_root"):
            with self.subTest(function=name):
                function_node = next(
                    node
                    for node in ast.walk(ast.parse(
                        inspect.getsource(getattr(self.module, name))
                    ))
                    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                    and node.name == name
                )
                calls_itself = any(
                    isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name)
                    and node.func.id == name
                    for node in ast.walk(function_node)
                )
                has_loop = any(
                    isinstance(
                        node,
                        (ast.For, ast.AsyncFor, ast.While, ast.comprehension),
                    )
                    for node in ast.walk(function_node)
                )

                self.assertTrue(calls_itself, "{} must recurse".format(name))
                self.assertFalse(has_loop, "{} must not use loops".format(name))


if __name__ == "__main__":
    unittest.main()
