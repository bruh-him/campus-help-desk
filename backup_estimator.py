"""Estimate backup size, storage fit and ideal transfer time."""
import math

# Warn if the backup leaves less than 10% of available storage.
LOW_SPACE_PERCENT = 10


def positive_number(prompt, number_type):
    """Repeat until a valid positive number is entered."""
    while True:
        try:
            value = number_type(input(prompt))
            if value > 0 and math.isfinite(value):
                return value
        except (ValueError, OverflowError):
            pass
        print("Invalid input. Enter a positive number of the requested type.")


def main():
    print("Campus Lab - Backup Estimator")
    file_count = positive_number("Number of files: ", int)
    total_mb = 0.0

    # Each file can have a different size.
    for file_number in range(1, file_count + 1):
        size = positive_number(f"Size of file {file_number} (MB): ", float)
        total_mb += size

    storage_gb = positive_number("Available storage (GB): ", float)
    speed_mbps = positive_number("Transfer speed (Mbps): ", float)

    available_mb = storage_gb * 1024
    total_gb = total_mb / 1024
    seconds = (total_mb * 8) / speed_mbps
    remaining_mb = available_mb - total_mb

    print("\n--- Backup estimate ---")
    print(f"Total size: {total_mb:.2f} MB ({total_gb:.3f} GB)")
    print(f"Estimated transfer time: {seconds:.2f} seconds ({seconds / 60:.2f} minutes)")

    if total_mb <= available_mb:
        print("Result: Backup fits.")
        print(f"Remaining storage: {remaining_mb:.2f} MB")
        remaining_percent = (remaining_mb / available_mb) * 100
        if remaining_percent < LOW_SPACE_PERCENT:
            print(f"Warning: Less than {LOW_SPACE_PERCENT}% of available storage remains.")
    else:
        print("Result: Backup does not fit.")
        print(f"Additional storage needed: {-remaining_mb:.2f} MB")


if __name__ == "__main__":
    main()
