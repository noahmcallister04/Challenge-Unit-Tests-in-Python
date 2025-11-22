import unittest
from datetime import datetime
import sys

from model import validate_date_format


class TestSymbolValidation(unittest.TestCase):
    """Test symbol: capitalized, 1-7 alpha characters"""
    
    def validate_symbol(self, symbol):
        """Validate symbol is capitalized, 1-7 alpha characters"""
        if not symbol:
            return False
        if not symbol.isupper():
            return False
        if not symbol.isalpha():
            return False
        if len(symbol) < 1 or len(symbol) > 7:
            return False
        return True
    
    def test_valid_capitalized_symbols(self):
        """Test valid capitalized symbols"""
        valid_symbols = ['A', 'AAPL', 'GOOGL', 'MSFT', 'IBM', 'AMZN', 'ABCDEFG']
        for symbol in valid_symbols:
            with self.subTest(symbol=symbol):
                self.assertTrue(self.validate_symbol(symbol))
    
    def test_lowercase_symbols(self):
        """Test lowercase symbols are invalid"""
        invalid_symbols = ['aapl', 'googl', 'a']
        for symbol in invalid_symbols:
            with self.subTest(symbol=symbol):
                self.assertFalse(self.validate_symbol(symbol))
    
    def test_mixed_case_symbols(self):
        """Test mixed case symbols are invalid"""
        invalid_symbols = ['Aapl', 'GoOgL', 'MsFt']
        for symbol in invalid_symbols:
            with self.subTest(symbol=symbol):
                self.assertFalse(self.validate_symbol(symbol))
    
    def test_non_alpha_characters(self):
        """Test symbols with non-alpha characters are invalid"""
        invalid_symbols = ['AAPL1', 'GOO$L', 'MS-FT', 'A@PL', '123']
        for symbol in invalid_symbols:
            with self.subTest(symbol=symbol):
                self.assertFalse(self.validate_symbol(symbol))
    
    def test_symbol_length(self):
        """Test symbol length constraint (1-7 characters)"""
        # Valid lengths
        self.assertTrue(self.validate_symbol('A'))  # 1 character
        self.assertTrue(self.validate_symbol('ABCDEFG'))  # 7 characters
        
        # Invalid lengths
        self.assertFalse(self.validate_symbol(''))  # 0 characters
        self.assertFalse(self.validate_symbol('ABCDEFGH'))  # 8 characters


class TestChartTypeValidation(unittest.TestCase):
    """Test chart type: 1 numeric character, 1 or 2"""
    
    def validate_chart_type(self, chart_type):
        """Validate chart type is 1 or 2"""
        try:
            value = int(chart_type)
            return value == 1 or value == 2
        except (ValueError, TypeError):
            return False
    
    def test_valid_chart_types(self):
        """Test valid chart types (1 or 2)"""
        self.assertTrue(self.validate_chart_type(1))
        self.assertTrue(self.validate_chart_type(2))
        self.assertTrue(self.validate_chart_type('1'))
        self.assertTrue(self.validate_chart_type('2'))
    
    def test_invalid_numeric_values(self):
        """Test invalid numeric values"""
        invalid_values = [0, 3, 4, 5, -1]
        for value in invalid_values:
            with self.subTest(value=value):
                self.assertFalse(self.validate_chart_type(value))
    
    def test_non_numeric_values(self):
        """Test non-numeric values are invalid"""
        invalid_values = ['a', 'bar', 'line', '']
        for value in invalid_values:
            with self.subTest(value=value):
                self.assertFalse(self.validate_chart_type(value))


class TestTimeSeriesValidation(unittest.TestCase):
    """Test time series: 1 numeric character, 1-4"""
    
    def validate_time_series(self, time_series):
        """Validate time series is 1, 2, 3, or 4"""
        try:
            value = int(time_series)
            return value in [1, 2, 3, 4]
        except (ValueError, TypeError):
            return False
    
    def test_valid_time_series(self):
        """Test valid time series values (1, 2, 3, 4)"""
        valid_values = [1, 2, 3, 4, '1', '2', '3', '4']
        for value in valid_values:
            with self.subTest(value=value):
                self.assertTrue(self.validate_time_series(value))
    
    def test_invalid_numeric_values(self):
        """Test invalid numeric values"""
        invalid_values = [0, 5, 6, -1]
        for value in invalid_values:
            with self.subTest(value=value):
                self.assertFalse(self.validate_time_series(value))
    
    def test_non_numeric_values(self):
        """Test non-numeric values are invalid"""
        invalid_values = ['a', 'daily', 'weekly', '']
        for value in invalid_values:
            with self.subTest(value=value):
                self.assertFalse(self.validate_time_series(value))


class TestStartDateValidation(unittest.TestCase):
    """Test start date: date type YYYY-MM-DD"""
    
    def test_valid_date_format(self):
        """Test valid YYYY-MM-DD format"""
        valid_dates = [
            '2024-01-01',
            '2024-12-31',
            '2020-02-29',  # Leap year
            '2023-06-15'
        ]
        for date_str in valid_dates:
            with self.subTest(date=date_str):
                result = validate_date_format(date_str)
                self.assertIsNotNone(result)
                self.assertIsInstance(result, datetime)
    
    def test_invalid_date_format(self):
        """Test invalid date formats"""
        invalid_dates = [
            '01-01-2024',  # Wrong order
            '2024/01/01',  # Wrong separator
            '24-01-01',    # 2-digit year
            '2024-13-01',  # Invalid month
            '2024-01-32',  # Invalid day
            '2023-02-29'   # Not a leap year
        ]
        for date_str in invalid_dates:
            with self.subTest(date=date_str):
                result = validate_date_format(date_str)
                self.assertIsNone(result)
    
    def test_malformed_dates(self):
        """Test malformed date strings"""
        invalid_dates = ['', 'not-a-date', '2024', 'January 1, 2024']
        for date_str in invalid_dates:
            with self.subTest(date=date_str):
                result = validate_date_format(date_str)
                self.assertIsNone(result)


class TestEndDateValidation(unittest.TestCase):
    """Test end date: date type YYYY-MM-DD"""
    
    def test_valid_date_format(self):
        """Test valid YYYY-MM-DD format"""
        valid_dates = [
            '2024-01-01',
            '2024-12-31',
            '2020-02-29',  # Leap year
            '2023-06-15'
        ]
        for date_str in valid_dates:
            with self.subTest(date=date_str):
                result = validate_date_format(date_str)
                self.assertIsNotNone(result)
                self.assertIsInstance(result, datetime)
    
    def test_invalid_date_format(self):
        """Test invalid date formats"""
        invalid_dates = [
            '01-01-2024',  # Wrong order
            '2024/01/01',  # Wrong separator
            '24-01-01',    # 2-digit year
            '2024-13-01',  # Invalid month
            '2024-01-32',  # Invalid day
            '2023-02-29'   # Not a leap year
        ]
        for date_str in invalid_dates:
            with self.subTest(date=date_str):
                result = validate_date_format(date_str)
                self.assertIsNone(result)
    
    def test_malformed_dates(self):
        """Test malformed date strings"""
        invalid_dates = ['', 'not-a-date', '2024', 'January 1, 2024']
        for date_str in invalid_dates:
            with self.subTest(date=date_str):
                result = validate_date_format(date_str)
                self.assertIsNone(result)


def run_tests():
    """Run all tests and display results"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestSymbolValidation))
    suite.addTests(loader.loadTestsFromTestCase(TestChartTypeValidation))
    suite.addTests(loader.loadTestsFromTestCase(TestTimeSeriesValidation))
    suite.addTests(loader.loadTestsFromTestCase(TestStartDateValidation))
    suite.addTests(loader.loadTestsFromTestCase(TestEndDateValidation))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("="*70)
    
    return result


if __name__ == '__main__':
    run_tests()