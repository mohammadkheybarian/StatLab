import statistics
import math
def analyze_data(data):
    if not data:
        raise ValueError("Dataset cannot be empty.")

    if len(data) < 2:
        raise ValueError("At least two observations are required.")

    if any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in data):
        raise ValueError("All values must be numeric.")

    if any(not math.isfinite(x) for x in data):
        raise ValueError("All values must be finite numbers.")
    sorted_data = sorted(data)
    mean = statistics.mean(data)
    median = statistics.median(data)
    mode = statistics.multimode(data)
    data_range = max(data) - min(data)
    population_variance = statistics.pvariance(data)
    sample_variance = statistics.variance(data)
    population_std = statistics.pstdev(data)
    sample_std = statistics.stdev(data)
    quartiles = statistics.quantiles(
        data,
        n=4,
        method="inclusive"
    )
    q1 , q2 , q3 = quartiles
    iqr = q3 - q1
    results = {
        "count": len(data),
        "mean": mean,
        "median": median,
        "mode": mode,
        "range": data_range,
        "population_variance": population_variance,
        "sample_variance": sample_variance,
        "population_std": population_std,
        "sample_std": sample_std,
        "q1": q1,
        "q2": q2,
        "q3": q3,
        "iqr": iqr,
        "sorted_data": sorted_data
    }

    return results
if __name__ == "__main__":
    data = [2,14,23,5,5,6,8,41]
    result = analyze_data(data)
    for k , v in result.items():
        print(f"{k} : {v}")