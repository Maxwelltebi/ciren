# Workshop quiz

Students answer the same questions at the start of day 1 and the end of day 2. They may write "I don't know". Give one point for each correct answer. Print only the questions.

## Questions

1. What type of value does `input()` give you?
2. What does `print(7 // 2)` show?
3. What does this code print?

   ```python
   for n in range(3):
       print(n)
   ```

4. `foods = ["waakye", "kenkey", "banku"]`. How do you get "kenkey" from this list?
5. `prices = {"rice": 30}`. How do you add a price of 12 for "gari"?
6. What does `return` do in a function?
7. What error does `float("")` cause?
8. What command installs the pandas package?
9. Why do we remove repeated rows before we calculate an average?
10. Name two things every chart needs so that a reader can understand it.

## Answers for mentors

1. Text, also called a string or `str`
2. `3`
3. `0`, `1`, and `2`, each on its own line
4. `foods[1]`
5. `prices["gari"] = 12`
6. It sends a value back to the code that called the function, and ends the function
7. `ValueError`
8. `python -m pip install pandas`, or `pip install pandas`
9. A repeated row is counted twice, which can make the average wrong
10. Any two of: a title, axis labels, units
