# John Pye Auction Search

This is a web application to search for products on John Pye auctions.

## Setup

1.  **Install dependencies:**
    ```
    pip install -r requirements.txt
    ```

2.  **Set environment variables:**
    *   `EDENAI_API_KEY`: Your API key for the Eden AI API.
    *   `PRICEAPI_API_KEY`: Your API key for the PriceAPI.

3.  **Initialize the database:**
    ```
    export FLASK_APP=main.py
    flask db upgrade
    ```

4.  **Run the application:**
    ```
    python3 main.py
    ```
