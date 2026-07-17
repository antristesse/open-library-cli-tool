import requests

def fetch_data(subject):
    API_URL = f"https://openlibrary.org/search.json?subject={subject}"
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return {}

def process_data(data):
    """Extract and transform the fields"""
    records = data.get("docs", [])  # or "results", depending on your API
    result = []
    for record in records[:10]:
        result.append({
            "title": record.get("title", "Unknown"),
            "author": record.get("author_name", ["Unknown"])[0],
            "year": record.get("first_publish_year", "Unknown"),
            "series_name": record.get("series_name", ["Unknown"])
        })
    return result

def display_results(records):
    """Display books in a readable format."""
    if not records:
        print("No results found.")
        return
    print("\nBook(s) found:\n")
    for book in records:
        print(f"{book['title']} - {book.get('author', 'Unknown')}")

def main():
    """Entry point"""
    subject = input("Enter a subject: ").strip()
    if not subject:
        print("Please enter a subject")
        return

    data = fetch_data(subject)
    records = process_data(data)
    if not records:
        print("No data returned.")
        return
    display_results(records)

    query=input("\nEnter a book title for more details: ").strip().lower()
    results=[
        r for r in records
        if query in r.get("title","").lower()
    ]
    if not results:
        print("Book not found.")
        return
    book=results[0]
    print("\nBook details:")
    print(f"Title: {book['title']}")
    print(f"Author: {book['author']}")
    print(f"Publication year: {book['year']}")
    print(f"Series name: {', '.join(book['series_name'])}")

if __name__ == "__main__":
    main()