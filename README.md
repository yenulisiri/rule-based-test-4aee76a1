# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "The system shall perform addition of two floating-point numbers.",
      "The system shall perform subtraction of two floating-point numbers.",
      "The system shall perform multiplication of two floating-point numbers.",
      "The system shall perform division of two floating-point numbers, raising ValueError when the divisor (b) is 0.",
      "The system shall maintain the current calculation result by storing the result of the last performed operation and providing a method to retrieve it.",
      "The system shall provide functionality to reset the calculator state by setting the stored result to 0.0 upon user selection of the clear option.",
      "The system shall display a menu with available operations (Addition, Subtraction, Multiplication, Division, Clear, Exit) and the current result.",
      "The system shall handle user menu selection (choices 1-6) and floating-point number input, including validation for format and handling invalid entries.",
      "The system shall execute selected operations, get two numbers from the user, perform the operation, and display the result in the format \"num1 operator num2 = result\".",
      "The system shall manage application startup by displaying a welcome message and entering the main loop, continuously display the menu until exit is selected, and handle termination gracefully with a goodbye message."
    ],
    "non_functional_requirements": [
      "Operations shall complete within 1 second.",
      "Application shall not exceed 50MB of RAM.",
      "Application shall start within 3 seconds.",
      "System shall handle all input errors gracefully without crashing.",
      "Arithmetic operations shall maintain floating-point precision.",
      "System shall continue operation after handling errors.",
      "Menu options shall be clearly labeled and numbered.",
      "System shall provide immediate feedback for all user actions.",
      "Error messages shall be clear and informative.",
      "Users shall be able to return to main menu after each operation.",
      "Application shall follow object-oriented design principles.",
      "Business logic shall be separated from user interface.",
      "Code shall include appropriate comments and documentation."
    ],
    "constraints": [
      "Application limited to basic arithmetic operations.",
      "No support for complex mathematical functions.",
      "Single-user application (no concurrent usage).",
      "No data persistence between application sessions.",
      "Limited to floating-point number precision."
    ],
    "uml_entities": [
      {
        "name": "Calculator",
        "attributes": [
          "result: float"
        ],
        "methods": [
          "__init__()",
          "add(a: float, b: float): float",
          "subtract(a: float, b: float): float",
          "multiply(a: float, b: float): float",
          "divide(a: float, b: float): float",
          "getResult(): float",
          "clear(): void"
        ]
      },
      {
        "name": "CalculatorUI",
        "attributes": [
          "calculator: Calculator"
        ],
        "methods": [
          "__init__()",
          "start(): void",
          "showMenu(): void",
          "getNumberInput(prompt: str): float",
          "performCalculation(choice: str): void"
        ]
      }
    ],
    "relationships": [
      {
        "from": "CalculatorUI",
        "to": "Calculator",
        "type": "aggregation",
        "label": "uses"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "CalculatorUI",
          "type": "boundary"
        },
        {
          "name": "Calculator",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "CalculatorUI",
          "message": "startApplication()"
        },
        {
          "order": 2,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayMenu()"
        },
        {
          "order": 3,
          "from": "User",
          "to": "CalculatorUI",
          "message": "selectOperation(\"1\" for Addition)"
        },
        {
          "order": 4,
          "from": "CalculatorUI",
          "to": "User",
          "message": "requestNumber(\"Enter first number:\")"
        },
        {
          "order": 5,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(value1)"
        },
        {
          "order": 6,
          "from": "CalculatorUI",
          "to": "User",
          "message": "requestNumber(\"Enter second number:\")"
        },
        {
          "order": 7,
          "from": "User",
          "to": "CalculatorUI",
          "message": "enterNumber(value2)"
        },
        {
          "order": 8,
          "from": "CalculatorUI",
          "to": "Calculator",
          "message": "add(value1, value2)"
        },
        {
          "order": 9,
          "from": "Calculator",
          "to": "CalculatorUI",
          "message": "return sum"
        },
        {
          "order": 10,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayCalculationResult(value1 + \" + \" + value2 + \" = \" + sum)"
        },
        {
          "order": 11,
          "from": "CalculatorUI",
          "to": "User",
          "message": "displayMenu()"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "End User",
          "alias": "AU"
        }
      ],
      "system_boundary": {
        "name": "Calculator Application",
        "use_cases": [
          {
            "name": "Perform Addition",
            "alias": "UC_ADD"
          },
          {
            "name": "Perform Subtraction",
            "alias": "UC_SUB"
          },
          {
            "name": "Perform Multiplication",
            "alias": "UC_MUL"
          },
          {
            "name": "Perform Division",
            "alias": "UC_DIV"
          },
          {
            "name": "Clear Result",
            "alias": "UC_CLR"
          },
          {
            "name": "Display Main Menu",
            "alias": "UC_MENU"
          },
          {
            "name": "Enter Menu Selection",
            "alias": "UC_MENUSLCT"
          },
          {
            "name": "Enter Number Input",
            "alias": "UC_NUMIN"
          },
          {
            "name": "Execute Operation",
            "alias": "UC_EXEC"
          },
          {
            "name": "Exit Application",
            "alias": "UC_EXIT"
          }
        ]
      },
      "associations": [
        {
          "from": "AU",
          "to": "UC_ADD"
        },
        {
          "from": "AU",
          "to": "UC_SUB"
        },
        {
          "from": "AU",
          "to": "UC_MUL"
        },
        {
          "from": "AU",
          "to": "UC_DIV"
        },
        {
          "from": "AU",
          "to": "UC_CLR"
        },
        {
          "from": "AU",
          "to": "UC_MENU"
        },
        {
          "from": "AU",
          "to": "UC_MENUSLCT"
        },
        {
          "from": "AU",
          "to": "UC_NUMIN"
        },
        {
          "from": "AU",
          "to": "UC_EXEC"
        },
        {
          "from": "AU",
          "to": "UC_EXIT"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-4aee76a1/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-4aee76a1/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
