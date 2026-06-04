import sys

if __name__ == "__main__":
    print("LOADING STATUS: Loading programs...")
    print()

    print("Checking dependencies:")
    try:
        import pandas as pd
        print(f"[OK] pandas ({pd.__version__})")
    except ImportError:
        print("[ERROR] pandas not installed")
        print("Install with:")
        print("pip install -r requirements.txt")
        print("or poetry install")
        sys.exit()
    try:
        import numpy as np
        print(f"[OK] numpy ({np.__version__})")
    except ImportError:
        print("[ERROR] numpy not installed")
        print("Install with:")
        print("pip install -r requirements.txt")
        print("or poetry install")
        sys.exit()
    try:
        import matplotlib
        import matplotlib.pyplot as plt
        print(f"[OK] matplotlib ({matplotlib.__version__})")
    except ImportError:
        print("[ERROR] matplotlib not installed")
        print("Install with:")
        print("pip install -r requirements.txt")
        print("or poetry install")
        sys.exit()

    print("Analyzing Matrix data...")
    print("Processing 1000 data points...")
    print("Generating visualization...")
    print()

    data = np.random.randint(0, 100, 50)

    table = pd.DataFrame(data, columns=["power"])
    print(table.head(20))
    print(table.tail())
    print()
    print(f"Average power: {table['power'].mean()}")

    plt.scatter(range(len(data)), data)
    plt.title("Matrix Power Levels")
    plt.xlabel("Data Point")
    plt.ylabel("Power")
    plt.savefig("matrix_analysis.png")

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")
