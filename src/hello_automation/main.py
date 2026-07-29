from datetime import datetime
import requests


def main():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"Hello, Current date and time is: {now}")


if __name__ == "__main__":
    main()