import unittest

from main import label_states_topology


class TestLabelStatesTopology(unittest.TestCase):

    def test_bfs_branching_graph(self):
        graph = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["E"],
            "D": [],
            "E": [],
        }
        self.assertEqual(
            label_states_topology(graph, "A", "bfs"),
            {"A": "q0", "B": "q1", "C": "q2", "D": "q3", "E": "q4"},
        )

    def test_dfs_branching_graph(self):
        graph = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["E"],
            "D": [],
            "E": [],
        }
        self.assertEqual(
            label_states_topology(graph, "A", "dfs"),
            {"A": "q0", "C": "q1", "E": "q2", "B": "q3", "D": "q4"},
        )

    def test_cycle_does_not_repeat_states(self):
        graph = {"A": ["B"], "B": ["C"], "C": ["A"]}
        self.assertEqual(
            label_states_topology(graph, "A", "bfs"),
            {"A": "q0", "B": "q1", "C": "q2"},
        )

    def test_single_state(self):
        self.assertEqual(
            label_states_topology({"A": []}, "A"),
            {"A": "q0"},
        )

    def test_unreachable_state_is_not_labeled(self):
        graph = {"A": ["B"], "B": [], "Z": []}
        self.assertEqual(
            label_states_topology(graph, "A", "bfs"),
            {"A": "q0", "B": "q1"},
        )

    def test_invalid_strategy(self):
        with self.assertRaises(ValueError):
            label_states_topology({"A": []}, "A", "random")


if __name__ == "__main__":
    unittest.main()
