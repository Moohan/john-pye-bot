from playwright.sync_api import sync_playwright
from app import app, db
from app.models import Listing
from urllib.parse import urljoin

def scrape_listing_details(page, listing_url):
    try:
        page.goto(listing_url, timeout=60000)
        page.screenshot(path='/home/jules/verification/listing_details.png')
        description_element = page.locator('.fusion-text-32 p')
        description = description_element.inner_text() if description_element.count() > 0 else "No description found."
        # Placeholder for price, as it's not always present
        price = "Price not available"
        return description, price
    except Exception as e:
        print(f"Error scraping listing details: {e}")
        return "No description found.", "Price not available"

def run_scraper():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        )
        page = context.new_page()
        base_url = "https://www.johnpye.co.uk/auctions/"
        page.goto(base_url, timeout=60000)

        # Handle cookie consent
        try:
            accept_button = page.locator('button:has-text("Accept")')
            if accept_button.is_visible(timeout=10000): # Wait up to 10 seconds
                accept_button.click()
                print("Accepted cookie consent.")
            else:
                print("Cookie consent banner not found or not visible.")
        except Exception as e:
            print(f"Could not handle cookie consent: {e}")

        try:
            # Wait for the listings to be present on the page
            page.wait_for_selector('article.fusion-post-card', timeout=60000)
            print("Auction listings loaded.")
        except Exception as e:
            print(f"Could not find auction listings: {e}")
            browser.close()
            return

        page.screenshot(path='/home/jules/verification/auctions_page.png')
        print(f"Loaded page: {page.title()}")

        with app.app_context():
            # Clear existing data
            Listing.query.delete()
            db.session.commit()

            items = page.locator('article.fusion-post-card').all()
            print(f"Found {len(items)} items.")

            for item in items:
                try:
                    title_element = item.locator('h2.fusion-post-card-title a')
                    if title_element.count() == 0:
                        continue

                    title = title_element.inner_text()
                    listing_url = title_element.get_attribute('href')
                    if not listing_url.startswith('http'):
                        listing_url = urljoin(base_url, listing_url)

                    print(f"Processing item: {title} - {listing_url}")

                    image_element = item.locator('.fusion-post-card-image img')
                    image_url = image_element.get_attribute('src') if image_element.count() > 0 else None

                    description, price = scrape_listing_details(page, listing_url)

                    new_listing = Listing(
                        title=title,
                        listing_url=listing_url,
                        image_url=image_url,
                        description=description,
                        price=price
                    )

                    db.session.add(new_listing)
                    print(f"Added new listing: {title}")

                except Exception as e:
                    print(f"Error parsing an item: {e}")
                    continue

            try:
                db.session.commit()
                print("Scraping complete and data saved to the database.")
            except Exception as e:
                db.session.rollback()
                print(f"Error saving to the database: {e}")

if __name__ == '__main__':
    run_scraper()
