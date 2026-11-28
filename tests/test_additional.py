import unittest
import copy

from scheduling.data_validation import Task
from scheduling.bfs import bfs_search
from scheduling.ucs import ucs_search
from scheduling.greedy import greedy_search
from scheduling.astar import astar_search


ALGORITHMS = (
    bfs_search,
    ucs_search,
    greedy_search,
    astar_search,
)


class AdditionalSearchTests(unittest.TestCase):

    def test_single_task_project(self):
        """Verify that all algorithms can schedule a single task."""
        tasks = {
            'T01': Task('T01', 5, (), 1)
        }

        for algorithm in ALGORITHMS:
            with self.subTest(algorithm=algorithm.__name__):
                result = algorithm(tasks, 2)

                self.assertEqual(result['status'], 'solved')
                self.assertEqual(result['makespan'], 5)
                self.assertTrue(result['schedule_valid'])

    def test_long_duration_tasks(self):
        """Verify that algorithms handle long task durations."""
        tasks = {
            'T01': Task('T01', 100, (), 1),
            'T02': Task('T02', 200, ('T01',), 1),
            'T03': Task('T03', 300, ('T02',), 1)
        }

        for algorithm in ALGORITHMS:
            with self.subTest(algorithm=algorithm.__name__):
                result = algorithm(tasks, 2)

                self.assertEqual(result['status'], 'solved')
                self.assertEqual(result['makespan'], 600)
                self.assertTrue(result['schedule_valid'])

    def test_input_data_not_modified(self):
        """Verify that algorithms do not modify the original tasks."""
        tasks = {
            'T01': Task('T01', 3, (), 1),
            'T02': Task('T02', 4, ('T01',), 1),
            'T03': Task('T03', 2, ('T01',), 1)
        }

        for algorithm in ALGORITHMS:
            with self.subTest(algorithm=algorithm.__name__):
                original_tasks = copy.deepcopy(tasks)

                result = algorithm(tasks, 2)

                self.assertEqual(result['status'], 'solved')
                self.assertEqual(tasks, original_tasks)


if __name__ == '__main__':
    unittest.main()