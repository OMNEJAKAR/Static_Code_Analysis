# Static Code Analysis

This project focuses on analyzing and improving code quality using static analysis tools — **Pylint**, **Flake8**, and **Bandit** — as part of the software maintenance and quality assurance process.

---

## 🧩 Known Issues Table

| **Tool** | **Line** | **Issue / Code** | **Description** | **Fix Applied** |
|-----------|-----------|------------------|------------------|------------------|
| **Pylint** | 1 | C0114 | Missing module docstring | Added descriptive module-level docstring |
| **Pylint** | 8, 14, 22, 25, 31, 36, 41 | C0116 | Missing function docstrings | Added concise docstrings for each function |
| **Pylint** | Multiple | C0103 | Function names not in `snake_case` | Renamed all functions to snake_case (e.g., `add_item`, `remove_item`) |
| **Pylint** | 8 | W0102 | Dangerous default value `[]` as argument | Changed default mutable argument to `None` and initialized inside the function |
| **Pylint** | 12 | C0209 | Non–f-string formatting | Replaced `%` formatting with f-string |
| **Pylint** | 19 | W0702 | Bare except used | Replaced with `except Exception as e:` and added logging |
| **Pylint** | 26, 32 | R1732 | Not using `with` for file operations | Used `with open(...)` context manager |
| **Pylint** | 26, 32 | W1514 | Missing encoding specification in `open()` | Added `encoding="utf-8"` |
| **Pylint** | 59 | W0123 | Use of `eval()` | Removed and replaced with a safe logging statement |
| **Pylint** | 2 | W0611 | Unused import `logging` | Removed unused import or used properly for structured logging |
| **Flake8** | Multiple | E302 | Expected 2 blank lines before functions | Added proper blank lines between functions |
| **Flake8** | 29 | E501 | Line too long (>79 characters) | Broke long log statement into multiple lines |
| **Bandit** | 19 | B110 | Bare `try/except/pass` | Fixed by catching specific exceptions and logging them |
| **Bandit** | 59 | B307 | Use of `eval()` (security risk) | Removed and replaced with safe logging mechanism |

---

## 🧠 Reflection

### 1. Which issues were the easiest to fix, and which were the hardest? Why?

- **Easiest fixes:** Style and formatting issues (like missing docstrings, wrong function naming style, and missing blank lines) were the easiest to fix since they mainly required following standard conventions (PEP8 and Pylint rules).  
- **Hardest fixes:** The issues involving *security risks* and *bad coding practices*—like using `eval()`, broad exception handling, and using global variables—were the hardest to fix because they required changing the code logic and restructuring functions to maintain the same behavior while improving safety and readability.

---

### 2. Did the static analysis tools report any false positives? If so, describe one example.

Most warnings were valid, but one could argue that **Pylint’s warning about using the `global` statement** might be a mild false positive. In this small script, it was needed to share state across functions. However, in larger applications, this would indeed be a bad practice, so the tool’s warning was contextually less relevant rather than completely wrong.

---

### 3. How would you integrate static analysis tools into your actual software development workflow?

- I would integrate **Pylint**, **Flake8**, and **Bandit** into the CI/CD pipeline (e.g., GitHub Actions or GitLab CI) so that every commit or pull request automatically runs code analysis before merging.  
- During local development, I would configure these tools in the IDE (like VS Code) to highlight warnings in real time, ensuring cleaner code before even committing changes.

---

### 4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?

- The final code is now **cleaner, safer, and more maintainable**.  
- **Readability** improved through better naming conventions and proper spacing.  
- **Robustness** improved because dangerous constructs like `eval()` and bare `except:` blocks were replaced with safer alternatives.  
- **Logging** and **error handling** were standardized, making the program’s runtime behavior easier to understand and debug.  
- Overall, the code adheres to Python best practices and would be easier for others to review or extend in a real project.

---

✅ **Final Result:**  
- **Pylint:** 10/10  
- **Flake8:** No issues  
- **Bandit:** No issues  
- The code meets static analysis and secure coding standards successfully.
