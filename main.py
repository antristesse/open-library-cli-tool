import requests

def fetch_data(subject):
    """Fetch books by subject from Open Library API."""
    API_URL = f"https://openlibrary.org/search.json?subject={subject}"
    response = requests.get(API_URL)
    response.raise_for_status()
    return response.json()

def main():
    subject = input("Enter a subject: ")

    data = fetch_data(subject)

    print(data.keys())


if __name__ == "__main__":
    main()