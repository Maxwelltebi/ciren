# Setup guide

Do this before day 1 if you can. Mentors will help you between 8:30 and 9:00 if something does not work.

## 1. Install Python

1. Go to https://www.python.org/downloads/ and download Python 3.10 or later.
2. Run the installer. **On Windows, tick "Add python.exe to PATH" if you see it.**
3. Open a terminal. On Windows, search for "Command Prompt" or "PowerShell". On a Mac, open "Terminal".
4. Run this command:

```
python --version
```

You should see `Python 3.` followed by other numbers. If the command is not found, try `py --version` on Windows or `python3 --version` on a Mac or Linux. Use the one that works in place of `python` in every lesson.

## 2. Choose an editor

Python usually comes with an editor named IDLE, which is enough for this workshop. You can also use Visual Studio Code or any editor you already know.

## 3. Get the workshop files

1. Open https://github.com/Maxwelltebi/ciren
2. Choose **Code**, then **Download ZIP**.
3. Open the ZIP file and copy the `python-foundations` folder to your Desktop.

Save your own programs in that folder. The day 2 programs need to find `data/market_prices.csv` inside it.

## 4. Run a program

Create a file named `hello.py` in the folder with this line:

```python
print("Hello from Python")
```

In the terminal, go to the folder and run the file:

```
cd Desktop/python-foundations
python hello.py
```

## 5. Install the day 2 packages

Do this before June 12, because the download can be slow at the venue.

```
python -m pip install pandas matplotlib
```

If your system refuses with the message "externally-managed-environment", ask a mentor to help you make a virtual environment.

## If you do not have a laptop

Tell us when you register. At the workshop, you can work in a pair and take turns typing. You can also practice in a web browser with Google Colab (https://colab.research.google.com), which needs an internet connection and a Google account.
