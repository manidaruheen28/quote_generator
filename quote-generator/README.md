
# Random Quote Generator

A simple web application built using Python Flask that fetches random quotes from an external API and stores them in an SQLite database.

## Features

- Fetch random quotes using an external API.
- Display quotes and their authors.
- Store quote history in SQLite.
- Display the latest 10 quotes.
- Prevent duplicate quotes.
- Handle API failures with friendly messages.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Requests Library
- DummyJSON Quotes API

## Installation and Setup

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder:

   cd quote-generator

3. Install dependencies:

   pip install -r requirements.txt

4. Run the application:

   python app.py

5. Open your browser and visit:

   http://127.0.0.1:5000

## Database

SQLite is used to store quote text, author name and fetched date/time.

The database is created automatically when the application starts.

## Screenshot

![Quote Generator](./screenshot/working.png)
