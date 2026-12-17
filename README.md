# Computer Infrastructure

This repository contains my assessment work for the Computer Infrastructure module.
The main work is contained in a single Jupyter notebook, in Python `problems.ipynb`.
Everything needed to run this notebook is included in this repository.

## Quick Look

- You can click [problems.ipynb](./problems.ipynb) in this repository and GitHub will display it in static format.
- You can view and run the notebook in [Google Colab](https://colab.research.google.com/github/Martynas-Ramonas/computer-infrastructure/blob/main/problems.ipynb).
- You can view the notebook using [nbviewer](https://nbviewer.org/github/Martynas-Ramonas/computer-infrastructure/blob/main/problems.ipynb).

## Running the notebook

1. Clone the repository using [Git](https://git-scm.com/) and open the project folder:

   ```bash
   git clone https://github.com/Martynas-Ramonas/computer-infrastructure.git
   cd computer-infrastructure
   ```
2. Make sure you have [Python](https://www.python.org/) installed. 
   An easy way to get Python is to use [uv](https://docs.astral.sh/uv/) or [Anaconda](https://www.anaconda.com/download).
3. Install the required packages: 

   ```bash
   pip install -r requirements.txt
   ```
4. Run the notebook:

   ```bash
   jupyter notebook problems.ipynb
   ```

## Dependencies

Install the packages listed in requirements.txt before running the notebook or script. An internet connection is needed to download fresh stock data from Yahoo Finance.

## About the Notebook

The notebook contains the solutions to the problems given as part of the Computer Infrastructure assessment.

The notebook downloads hourly prices for five stocks, compares percentage changes, and documents the script and weekly workflow.

## About the Author

Created by Martynas Ramonas as part of the Higher Diploma in Science in Data Analytics at ATU.

## Running the script. 
Run ./stocks.py on Linux or python stocks.py in Windows PowerShell, from the repo folder after installing dependencies. The script saves a CSV in data/ and a PNG in plots/.

## Files

- `problems.ipynb` - answers to the assessment problems
- `stocks.py` - script for downloading and plotting stock data
- `data` - downloaded stock data
- `plots` - generated plots
- `requirements.txt` - required Python packages
- `.github/workflows/stocks.yml` - runs the analysis every Wednesday at 08:15 UTC

