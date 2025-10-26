import unittest
from unittest.mock import patch, MagicMock
from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_calculator_initialization(self):
        self.assertIsInstance(self.calculator, Calculator)

    def test_add_positive_numbers(self):
        with patch('builtins.print') as mock_print:
            result = self.calculator.add(5.75, 3.25)
            self.assertTrue(result)
            mock_print.assert_called_with("Created new calculator")

    def test_add_negative_and_zero(self):
        with patch('builtins.print') as mock_print:
            result = self.calculator.add(-10.5, 0.0)
            self.assertTrue(result)
            mock_print.assert_called_with("Created new calculator")

    def test_subtract_method_exists(self):
        self.assertTrue(callable(self.calculator.subtract))

    def test_multiply_method_exists(self):
        self.assertTrue(callable(self.calculator.multiply))

    def test_divide_method_exists(self):
        self.assertTrue(callable(self.calculator.divide))

    def test_getResult_returns_none(self):
        self.assertIsNone(self.calculator.getResult())

    def test_clear_method_exists(self):
        self.assertTrue(callable(self.calculator.clear))

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    def test_calculatorui_initialization_with_calculator(self):
        self.assertIsInstance(self.ui, CalculatorUI)
        self.assertIsInstance(self.ui.calculator, Calculator)

    def test_calculatorui_initialization_without_calculator(self):
        ui = CalculatorUI()
        self.assertIsInstance(ui, CalculatorUI)
        self.assertIsNone(getattr(ui, 'calculator', None))

    def test_start_method_exists(self):
        self.assertTrue(callable(getattr(self.ui, 'start', None)))

    def test_showMenu_method_exists(self):
        self.assertTrue(callable(self.ui.showMenu))

    def test_getNumberInput_returns_none(self):
        self.assertIsNone(self.ui.getNumberInput("Enter a number: "))

    def test_performCalculation_method_exists(self):
        self.assertTrue(callable(self.ui.performCalculation))

    @patch('main.CalculatorUI.getNumberInput')
    @patch('main.CalculatorUI.showMenu')
    @patch('builtins.print')
    def test_ui_start_none_implementation(self, mock_print, mock_showMenu, mock_getNumberInput):
        mock_getNumberInput.return_value = None
        mock_showMenu.return_value = None

        self.ui.start()

class TestMainExecution(unittest.TestCase):
    @patch('main.CalculatorUI.start')
    def test_main_execution(self, mock_start):
        # Mock the CalculatorUI.start method to prevent actual execution
        mock_start.return_value = None

        # Execute the main block of code within a controlled environment
        import main

        # Assert that CalculatorUI.start was called
        self.assertTrue(mock_start.called)