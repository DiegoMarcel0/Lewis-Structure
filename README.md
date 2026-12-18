#  Lewis structures

> Generates lewis structure through an API an provides an external visualization of those structures


## About The Project

The project aims to provide a simple way to generate Lewis structures.

Given a molecule in text form (e.g., H2O), an API generates its Lewis structure using a set of rules. This logic is handled by an API.

A Flask component provides the visualization.


## Installation

## Usage

1. Clone the repo
   ```sh
   git clone https://github.com/DiegoMarcel0/Lewis-Structure
   ```
2. Create its enviroment & install dependencies with uv (from directory "lewis-api")
   ```sh
   uv venv
   # Activate it
   # ./.venv/Scripts/activate
   ```
3. Initialize server
    ```sh
    fastapi dev app/main.py
    ```
## Acknowledgments

Periodic table element data (`AtomicNumber`, `Symbol`, `Electronegativity`, `NumberofValence`, and `Period`) is based on `Periodic Table of Elements.csv` by [GoodmanSciences on GitHub Gist](https://gist.github.com/GoodmanSciences/c2dd862cd38f21b0ad36b8f96b4bf1ee).