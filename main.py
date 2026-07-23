from pathlib import Path


def get_directory_path():
    """Ask the user to enter a directory path and return the entered value."""

    directory_path = input("Enter directory path:")
    return directory_path


def validate_directory(directory_path):
    """Check whether the given path exists and is a directory."""

    path = Path(directory_path)

    if path.exists() and path.is_dir():
        return True

    return False


def main() -> None:
    directory_path = get_directory_path()

    if validate_directory(directory_path):
        print("\n✅ Directory is valid.")
    else:
        print("\n❌ Directory does not exist.")


if __name__ == "__main__":
    main()
