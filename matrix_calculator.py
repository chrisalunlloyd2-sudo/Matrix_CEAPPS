import sys
import json
import math

class MatrixCalculator:
    """
    KAI 9000: Scientific Calculator with Formula Lookup
    """
    def __init__(self, formula_db="/data/data/com.termux/files/home/.matrix_ide/database/formulas.json"):
        """Init.

        Args: formula_db.
        """
        self.formula_db = formula_db

    def calculate(self, expression):
        """Calculate.

        Args: expression.
        """
        try:
            # Enhanced environment for BEDMAS/scientific support
            safe_dict = {
                "sqrt": math.sqrt, "pi": math.pi, "sin": math.sin, "cos": math.cos,
                "tan": math.tan, "log": math.log, "exp": math.exp, "pow": math.pow
            }
            # eval supports BEDMAS naturally
            result = eval(expression, {"__builtins__": {}}, safe_dict)
            return {"status": "success", "result": result}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def add_formula(self, name, formula):
        """Add formula.

        Args: name, formula.
        """
        if os.path.exists(self.formula_db):
            with open(self.formula_db, 'r') as f:
                data = json.load(f)
        else:
            data = {"formulas": {}}
        
        data["formulas"][name] = formula
        with open(self.formula_db, 'w') as f:
            json.dump(data, f)
        return f"Formula '{name}' added."

    def extract_formulas_from_text(self, text):
        # Very simple regex to find potential formulas in text
        # Assumes format: name = formula
        """Extract formulas from text.

        Args: text.
        """
        import re
        matches = re.findall(r'(\w+)\s*=\s*([^;]+)', text)
        for name, formula in matches:
            self.add_formula(name.strip(), formula.strip())
        return f"Extracted {len(matches)} formulas."

if __name__ == "__main__":
    calc = MatrixCalculator()
    if len(sys.argv) > 1:
        expr = " ".join(sys.argv[1:])
        print(json.dumps(calc.calculate(expr)))
    else:
        print("Usage: python3 matrix_calculator.py 'math_expression'")
