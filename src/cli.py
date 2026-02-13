import getpass
from .checker import check_password


def main():
    password = getpass.getpass("Enter password (hidden): ")
    result = check_password(password)

    print("\n--- Result ---")
    print(f"Strength: {result['strength']}")
    print(f"Score: {result['score']}/100")
    print(f"Estimated Entropy: {result['entropy']} bits")

    if result["feedback"]:
        print("\nFeedback:")
        for item in result["feedback"]:
            print("-", item)


if __name__ == "__main__":
    main()
