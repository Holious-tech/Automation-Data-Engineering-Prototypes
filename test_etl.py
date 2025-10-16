import unittest
from etl_pipeline import ETLPipeline
import pandas as pd

class TestETL(unittest.TestCase):
    def test_transform(self):
        etl = ETLPipeline()
        df = pd.DataFrame({'col': [1, 2]})
        transformed = etl.transform(df)
        self.assertEqual(transformed['transformed_col'].tolist(), [2, 4])

if __name__ == "__main__":
    unittest.main()
