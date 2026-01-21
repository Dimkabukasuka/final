import unittest
import pandas as pd
from final.data_loader import load_csv
from final.data_cleaning import fill_missing, drop_duplicates
from final.data_validation import validate_duplicates

class TestDataFunctions(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            'A': [1, 2, None, 2],
            'B': ['x', 'y', 'y', 'y']
        })
        self.df.to_csv('test.csv', index=False)

    def test_load_csv(self):
        df_loaded = load_csv('test.csv')
        self.assertEqual(len(df_loaded), 4)

    def test_fill_missing(self):
        df_filled = fill_missing(self.df, strategy='mean', columns=['A'])
        self.assertFalse(df_filled['A'].isnull().any())

    def test_drop_duplicates(self):
        df_nodup = drop_duplicates(self.df)
        self.assertLess(len(df_nodup), len(self.df))

    def test_validate_duplicates(self):
        dups = validate_duplicates(self.df)
        self.assertGreaterEqual(dups, 1)

if __name__ == '__main__':
    unittest.main()
