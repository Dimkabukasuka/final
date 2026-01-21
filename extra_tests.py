import unittest
import pandas as pd
from data_loader import load_csv, load_excel
from data_cleaning import fill_missing, drop_duplicates, encode_onehot, encode_label, scale_features, convert_dates
from data_validation import validate_missing, validate_types, detect_outliers_iqr, detect_outliers_zscore
from data_analysis import basic_statistics, train_regression, train_classification

class ProjectExtraTests(unittest.TestCase):
    def setUp(self):
        self.df = pd.DataFrame({
            'A': [1, 2, None, 2, 3],
            'B': ['x', 'y', 'y', 'y', 'z'],
            'C': [10, 20, 30, 40, 50]
        })

    def test_fill_missing_median(self):
        df_filled = fill_missing(self.df, strategy='median', columns=['A'])
        self.assertFalse(df_filled['A'].isnull().any())

    def test_drop_duplicates(self):
        df_dup = pd.concat([self.df, self.df.iloc[[0]]], ignore_index=True)
        df_clean = drop_duplicates(df_dup)
        self.assertEqual(len(df_clean), len(self.df))

    def test_encode_onehot(self):
        df_encoded = encode_onehot(self.df, ['B'])
        self.assertIn('B_x', df_encoded.columns)

    def test_encode_label(self):
        df_label = encode_label(self.df, 'B')
        self.assertTrue(pd.api.types.is_integer_dtype(df_label['B']))

    def test_scale_features(self):
        df_scaled = scale_features(self.df, ['C'], method='minmax')
        self.assertAlmostEqual(df_scaled['C'].min(), 0)
        self.assertAlmostEqual(df_scaled['C'].max(), 1)

    def test_convert_dates(self):
        df = pd.DataFrame({'date': ['2020-01-01', '2020-02-01', None]})
        df_converted = convert_dates(df, ['date'])
        self.assertTrue(pd.api.types.is_datetime64_any_dtype(df_converted['date']))

    def test_validate_missing(self):
        missing = validate_missing(self.df)
        self.assertEqual(missing['A'], 1)

    def test_validate_types(self):
        types = validate_types(self.df)
        self.assertEqual(str(types['A']), 'float64')

    def test_detect_outliers_iqr(self):
        outliers = detect_outliers_iqr(self.df, 'C')
        self.assertTrue(isinstance(outliers, pd.DataFrame))

    def test_detect_outliers_zscore(self):
        outliers = detect_outliers_zscore(self.df, 'C')
        self.assertTrue(isinstance(outliers, pd.DataFrame))

    def test_basic_statistics(self):
        stats = basic_statistics(self.df)
        self.assertIn('mean', stats.columns)

    def test_train_regression(self):
        X = self.df[['A']].fillna(0)
        y = self.df['C']
        model, rmse = train_regression(X, y)
        self.assertTrue(rmse >= 0)

    def test_train_classification(self):
        X = self.df[['A']].fillna(0)
        y = [0, 1, 1, 0, 1]
        model, metrics = train_classification(X, y)
        self.assertIn('accuracy', metrics)

if __name__ == "__main__":
    unittest.main()
