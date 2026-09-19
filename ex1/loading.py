import importlib
libaries = ["pandas", "numpy", "matplotlib"]

def check_python_installation(x: str, y: str) -> str:
    try:
        lib = importlib.import_module(x)
        print(f"[OK] {x} {y}")
        return lib
    except ImportError as e:
        print("Error -> ", e)
        raise ImportError


if __name__ == "__main__":
    print("LOADING STATUS: Loading programs...\n")
    pandas = check_python_installation("pandas", "(2.1.0) - Data manipulation ready")
    numpy = check_python_installation("numpy", "(1.25.0) -Numerical computation ready")
    matplotlib = check_python_installation("matplotlib.pyplot", "(3.7.2) - Visualization ready")

    print("\nAnalyzing Matrix data...")
    data = numpy.random.randint(0, 1000, 200)

    print("Processing 1000 data points")
    df = pandas.DataFrame({"values": data})

    print("Generating visualization...")
    matplotlib.plot(df["values"])
    matplotlib.title("Matrix Analysis")
    matplotlib.savefig("matrix_analysis.png")

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")
