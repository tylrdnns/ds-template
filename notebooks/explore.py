import marimo

__generated_with = "0.13.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns

    mo.md("# Exploration")
    return mo, pd, np, plt, sns


@app.cell
def _(mo):
    mo.md("""
    ## Data Loading

    Load your data below and start exploring.
    """)
    return


if __name__ == "__main__":
    app.run()
