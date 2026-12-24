# 🐍 Python Data Analysis Toolkit

A beginner-friendly, menu-driven Python project for working with **1D and 2D numeric lists**. It demonstrates core Python concepts such as functions, recursion, global variables, `*args`, `**kwargs`, lambda expressions, `filter()`, `map()`, and sorting.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Type-Console%20Application-2ea44f)
![Dependencies](https://img.shields.io/badge/Dependencies-None-success)

---

## 📌 Project Overview

The **Python Data Analysis Toolkit** lets users enter their own numeric data or use built-in sample data, then perform common data operations through a simple console menu.

It supports both:
- **1D lists** — a single list of numbers.
- **2D lists** — a list containing multiple rows of numbers.

For calculations, 2D data is flattened into a 1D list when required.

## ✨ Features

| Menu option | Feature | What it does |
|---|---|---|
| 1 | 📥 Input Data | Accepts a 1D list, a 2D list, or sample data. |
| 2 | 📊 Display Summary | Shows count, minimum, maximum, sum, average, unique values, and duplicates. |
| 3 | 🧮 Factorial | Calculates a number's factorial using recursion. |
| 4 | 🔎 Filter & Square | Filters values greater than or equal to a threshold, then squares them. |
| 5 | ↕️ Sort Data | Sorts 1D data ascending/descending, or sorts each row of 2D data. |
| 6 | 📈 Multiple Return Values | Returns and displays minimum, maximum, sum, and average together. |
| 7 | 📚 Docstrings & `*args` | Displays function documentation and demonstrates variable-length arguments. |
| 8 | 🚪 Exit | Closes the application. |

## 🧠 Python Concepts Demonstrated

- User-defined functions (UDFs)
- Built-in functions: `min()`, `max()`, `sum()`, `len()`, `round()`, and `sorted()`
- Recursion
- Global variables
- `*args` and `**kwargs`
- Lambda expressions
- `filter()` and `map()`
- List methods and list comprehensions
- Multiple return values
- Docstrings and function attributes (`__name__`, `__doc__`)

## 🖥️ Screenshots

The screenshots below are stored in the repository's `assets/` folder. Keep the folder structure unchanged so the images render correctly on GitHub.

### Source code — data input and summary functions
![Source code overview](assets/code-overview.webp)

### Main menu and data-processing logic
![Main menu and processing logic](assets/menu-and-processing.webp)

### Sorting, statistics, and menu operations
![Sorting and statistics logic](assets/sorting-and-statistics.webp)

### Project folder
![Project folder](assets/project-folder.webp)

## ⚙️ Requirements

- Python **3.x**
- No third-party libraries are required.

## 🚀 How to Run

1. Download or clone this repository.
2. Open the project folder in a terminal or in your Python editor (for example, IDLE).
3. Run the program:

   ```bash
   python new_project.py
   ```

   On some Windows installations, you may need:

   ```bash
   py new_project.py
   ```

4. Choose an option from the main menu and follow the prompts.

## 🧪 Example Workflow

```text
--- Main Menu ---
1. Input Data
2. Display Summary (Built-in, global, **kwargs)
3. Factorial (Recursion)
4. Filter & Square (Lambda, filter, map)
5. Sort Data (sort & sorted)
6. Multiple Return Values
7. Show __doc__ & *args
8. Exit
Enter choice:
```

For example, choose **1** to enter data, then choose **2** to view its summary or **4** to filter and square values.

## 🔀 Program Flowchart

```mermaid
flowchart TD
    A([Start]) --> B[Initialize empty data and list type]
    B --> C[Display main menu]
    C --> D[/Get user's menu choice/]
    D --> E{Which option?}

    E -->|1. Input| F[Choose 1D, 2D, or sample data]
    F --> C

    E -->|2. Summary| G{Data available?}
    G -->|No| H[Show Enter data first]
    G -->|Yes| I[Flatten 2D data if needed]
    I --> J[Calculate summary, unique values, duplicates]
    J --> C
    H --> C

    E -->|3. Factorial| K[Read number and calculate recursively]
    K --> C

    E -->|4. Filter & Square| L{Data available?}
    L -->|No| H
    L -->|Yes| M[Filter by threshold and square values]
    M --> C

    E -->|5. Sort| N[Sort 1D list or each 2D row]
    N --> C

    E -->|6. Statistics| O[Return min, max, sum, and average]
    O --> C

    E -->|7. Documentation| P[Display docstrings and demonstrate args]
    P --> C

    E -->|8. Exit| Q([End])
    E -->|Invalid| R[Show Invalid choice]
    R --> C
```

## 📁 Repository Structure

```text
python-data-analysis-toolkit/
│
├── new_project.py
├── README.md
└── assets/
    ├── code-overview.webp
    ├── menu-and-processing.webp
    ├── sorting-and-statistics.webp
    └── project-folder.webp
```

> **Important:** Upload the entire `assets/` folder along with `README.md`. GitHub uses the relative image paths above to display the screenshots.

## 🎯 Learning Outcome

This project provides practical experience with Python lists, functions, control flow, recursion, functional programming tools, and basic data processing in a console application.

---

**Made with 🐍 Python | A hands-on Python learning project**
