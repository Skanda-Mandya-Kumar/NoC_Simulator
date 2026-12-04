import unittest
from model import *

class ModelTest(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(xy_route((0,0),(2,1)),[(0,0),(1,0),(2,0),(2,1)])

if __name__ == "__main__": unittest.main()
