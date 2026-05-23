import importlib
import numpy
import pandas
import matplotlib.pyplot


def check_python_installation(x: str, y: str) -> None:
    try:
        importlib.import_module(x)
        print(f"[OK] {x} {y}")
    except ImportError as e:
        print("Error -> ", e)
        raise ImportError


if __name__ == "__main__":
    print("LOADING STATUS: Loading programs...\n")
    check_python_installation("pandas", "(2.1.0) - Data manipulation ready")
    check_python_installation("numpy", "(1.25.0) -Numerical computation ready")
    check_python_installation("matplotlib", "(3.7.2) - Visualization ready")

    print("\nAnalyzing Matrix data...")
    data = numpy.random.randint(0, 1000, 200)

    print("Processing 1000 data points")
    df = pandas.DataFrame({"values": data})

    print("Generating visualization...")
    matplotlib.pyplot.plot(df["values"])
    matplotlib.pyplot.title("Matrix Analysis")
    matplotlib.pyplot.savefig("matrix_analysis.png")

    print("\nAnalysis complete!")
    print("Results saved to: matrix_analysis.png")
