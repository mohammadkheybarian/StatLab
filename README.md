# StatLab | Statistical Analysis Toolkit

A lightweight web-based statistical analysis application built with Python and Flask.

StatLab enables users to analyze numerical datasets and calculate essential descriptive statistical measures through a clean and responsive web interface.

[English](README.md) | [فارسی](README_FA.md)

---

Overview

StatLab is a web application designed to simplify descriptive statistical analysis.

Users can enter numerical datasets and instantly obtain important statistical measures related to central tendency, dispersion, and quartiles.

The project emphasizes clean code architecture, separation of concerns, input validation, and practical implementation of statistical concepts.

Features

- Calculate arithmetic mean.
- Calculate median.
- Identify all modes in a dataset.
- Calculate range.
- Calculate population variance and standard deviation.
- Calculate sample variance and standard deviation.
- Calculate first and third quartiles (Q1 and Q3).
- Calculate interquartile range (IQR).
- Support comma-separated, space-separated, and newline-separated inputs.
- Validate numerical inputs.
- Handle invalid data and calculation errors.
- Display statistical results through a responsive web interface.

Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web application framework |
| HTML5 | Page structure |
| CSS3 | User interface design |
| Statistics | Statistical calculations |
| Git | Version control |
| GitHub | Project hosting |

Project Structure

```text
StatLab/
│
├── app.py
├── calculations.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── requirements.txt
├── .gitignore
├── README.md
├── README_FA.md
└── LICENSE
```

Installation

1. Clone the repository

```bash
git clone https://github.com/mohammadkheybarian/StatLab.git
```

2. Navigate to the project directory

```bash
cd StatLab
```

3. Create a virtual environment

```bash
py -m venv myenv
```

4. Activate the virtual environment

**Windows:**

```bash
myenv\Scripts\activate
```

5. Install dependencies

```bash
pip install -r requirements.txt
```

Usage

Run the application:

```bash
python app.py
```

Open the local address displayed in your terminal, usually:

```text
http://127.0.0.1:5000
```

Enter your numerical dataset and click the **Analyze** button to view the results.

 Sample Input

```text
2, 4, 4, 4, 5, 5, 7, 9
```

Statistical Methods

StatLab uses Python's built-in `statistics` module.

| Measure | Description |
|---|---|
| Mean | Arithmetic average |
| Median | Middle value of an ordered dataset |
| Mode | Most frequent value(s) |
| Range | Difference between maximum and minimum |
| Population Variance | Variance of the entire population |
| Sample Variance | Sample variance |
| Population Standard Deviation | Population dispersion measure |
| Sample Standard Deviation | Sample dispersion measure |
| Quartiles | Division of ordered data into four parts |
| IQR | Difference between Q3 and Q1 |

**Quartile Method:** The `inclusive` method is used for quartile calculations.

Design Principles

- Separation of statistical logic from web application logic.
- Modular and maintainable code structure.
- Input validation and error handling.
- No unnecessary database dependencies.
- No JavaScript dependency in the initial version.
- Responsive and user-friendly interface.

Project Goals

StatLab is a practical project focused on applying Python programming concepts, developing web applications with Flask, implementing statistical calculations, and building maintainable software.

License

This project is licensed under the MIT License.

Author

**Mohammad Kheybarian**

GitHub: [@mohammadkheybarian](https://github.com/mohammadkheybarian)

Repository: [StatLab](https://github.com/mohammadkheybarian/StatLab)