# Machine Learning

My learning journey through Python, data analysis and machine learning — from Python fundamentals all the way to implementing ML algorithms from scratch.

Folders are numbered in the order I worked through the topics.

## Contents

### Python fundamentals
| Folder | Topics |
|---|---|
| `1 PYTHON FUNDAMENTAL PART 1` | Basics |
| `2 python fundamental part 2` | Functions, loops |
| `3 python fundamental part 3` | Lists, tuples, sets, dictionaries, slicing, string formatting, f-strings |
| `4 python oops` | Classes, constructors, instance/class/static methods, encapsulation, inheritance (multilevel, multiple), polymorphism, duck typing, abstraction + assignments |
| `5 pythomn file` | File handling, `with`, JSON load/dump, try/except, list comprehensions |

### Data analysis & visualization
| Folder | Topics |
|---|---|
| `8 thinking data` | Thinking in terms of data, working with JSON data |
| `9 numpy` | NumPy arrays and operations |
| `10 and 11 pandas` | Pandas DataFrames, cleaning, sorting, exercises (Titanic, IRIS, air quality, employee data) |
| `15 apis` | Collecting data from APIs and web scraping, cleaning the scraped data |
| `18 matplot` | Matplotlib basics |
| `19 matplot2 and SEABORN` | Advanced Matplotlib and Seaborn |

### Machine learning (scikit-learn)
`23 24 25 ml /`

| Notebook | Model | Dataset |
|---|---|---|
| `linearregression.ipynb` | Linear Regression (R², adjusted R², one-hot encoding) | Insurance |
| `Lasso_regression.ipynb` | Lasso Regression, alpha tuning with `LassoCV` | Insurance |
| `logistic_regression.ipynb` | Logistic Regression, confusion matrix, classification report, scaling | Heart disease |
| `naive_bayes.ipynb` | Gaussian Naive Bayes | Heart disease |
| `knn.ipynb` | K-Nearest Neighbors, choosing K, `GridSearchCV`, pipelines | Heart disease |
| `allmodels.ipynb` | Comparison of Linear, Logistic, Naive Bayes and KNN | IRIS |

### ML algorithms from scratch (NumPy)
`26 scratchimple/`

| Notebook | Implementation |
|---|---|
| `linearscracth.ipynb` | Linear Regression using gradient descent and OLS (closed form) |
| `logisticregression.ipynb` | Logistic Regression using gradient descent |
| `13) knn.ipynb` | KNN classifier with Euclidean distance |

## Tech stack
Python · NumPy · Pandas · Matplotlib · Seaborn · scikit-learn · Jupyter Notebook

## Running locally
```bash
git clone https://github.com/utkarshwrks/MachineLearning.git
cd MachineLearning
pip install numpy pandas matplotlib seaborn scikit-learn jupyter
jupyter notebook
```
