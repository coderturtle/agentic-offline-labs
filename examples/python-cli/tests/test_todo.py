import unittest, os
from app.todo import add, list_items, done, DB

class TestTodo(unittest.TestCase):
    def setUp(self):
        if os.path.exists(DB): os.remove(DB)

    def test_add_and_list(self):
        n = add('write tests')
        self.assertEqual(n, 1)
        items = list_items()
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]['text'], 'write tests')

    def test_done_marks_item(self):
        add('write tests')
        done(1)
        self.assertTrue(list_items()[0]['done'])

    def test_done_bad_index(self):
        with self.assertRaises(IndexError):
            done(2)

if __name__ == '__main__':
    unittest.main()
