# AI Coding – Bug Fix Case Study

## 1. Objective

To use AI assistance to identify, understand and fix a Python programming error.

## 2. Error Encountered

During Python application development, I encountered a NameError because a variable named `result` was used before it was assigned a value.

## 3. Incorrect Code

```python
print(result)
```

## 4. Error

```text
NameError: name 'result' is not defined
```

## 5. Corrected Code

```python
result = 100
print(result)
```

## 6. Expected Output

```text
100
```

## 7. Explanation

- The original code attempted to print a variable that had not been defined.
- Python raised a NameError.
- I corrected the issue by assigning a value to the variable before using it.
- The corrected code executes successfully.

## 8. Testing

Test case: Run the corrected Python program.

Expected result: The value 100 is displayed.

Actual result: 100.

## 9. Learning Outcome

I learned how variable initialization works in Python and how AI assistance can help explain programming errors and possible corrections.

**Note:** This is a minimal demonstration of the error and correction. It is not a claim that the entire project was debugged using this example.
