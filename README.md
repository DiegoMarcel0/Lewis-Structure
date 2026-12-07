#  Lewis structures

> Generates lewis structure through an API an provides an external visualization of those structures


## About The Project

The project aims to provide a simple way to generate Lewis structures.

Given a molecule in text form (e.g., H2O), an API generates its Lewis structure using a set of rules. This logic is handled by an API.

A Flask component provides the visualization.


## Installation

1. Clone the repo
   ```sh
   git clone https://github.com/DiegoMarcel0/Lewis-Structure
   ```
2. Create its enviroment & install dependencies
   ```sh
   python -m venv venv
   # Activate it
   pip install -r requirements.txt
   ```
3. Initialize server
    ```sh
    fastapi dev app/main.py
    ```
## Usage
