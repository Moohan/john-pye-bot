import requests
import json
import time
import threading
from app import app, db
from app.models import Listing

def calculate_total_cost(hammer_price_str):
    try:
        hammer_price = float(hammer_price_str.replace('£', '').replace(',', ''))
    except (ValueError, AttributeError):
        return None, None, None

    buyer_premium = hammer_price * app.config['BUYER_PREMIUM']
    subtotal = hammer_price + buyer_premium
    vat = subtotal * app.config['VAT']
    total_cost = subtotal + vat

    return total_cost, buyer_premium, vat

def analyze_image(image_url):
    api_key = app.config['EDENAI_API_KEY']
    headers = {"Authorization": f"Bearer {api_key}"}
    url = "https://api.edenai.run/v2/image/object_detection"
    json_payload = {
        "providers": "clarifai",
        "file_url": image_url,
        "fallback_providers": ""
    }

    try:
        response = requests.post(url, json=json_payload, headers=headers)
        response.raise_for_status()
        result = response.json()
        app.logger.info(f"Eden AI API response: {result}")

        all_labels = []
        for provider, data in result.items():
            if data.get('status') == 'success':
                all_labels.extend(data.get('items', []))
        return all_labels

    except requests.exceptions.RequestException as e:
        app.logger.error(f"Error calling Eden AI API: {e}")
        return None

def get_rrp_for_listing(listing):
    api_key = app.config['PRICEAPI_API_KEY']
    url = 'https://api.priceapi.com/jobs'
    params = {
        'token': api_key,
        'source': 'google_shopping',
        'country': 'uk',
        'topic': 'product_and_offers',
        'key': 'term',
        'values': listing.title,
    }

    try:
        response = requests.post(url, data=params)
        response.raise_for_status()
        job = response.json()
        app.logger.info(f"PriceAPI job response: {job}")

        if 'job_id' not in job:
            app.logger.error("PriceAPI did not return a job_id.")
            return

        # Wait for the job to finish
        while True:
            job_status_url = f"https://api.priceapi.com/jobs/{job['job_id']}"
            status_response = requests.get(job_status_url, params={'token': api_key})
            status_response.raise_for_status()
            status_data = status_response.json()
            if status_data['status'] == 'finished':
                download_url = f"https://api.priceapi.com/jobs/{job['job_id']}/download.json"
                data_response = requests.get(download_url, params={'token': api_key})
                data_response.raise_for_status()
                data = data_response.json()
                # Assuming the first result is the correct one
                if data['results'] and data['results'][0]['offers']:
                    rrp = data['results'][0]['offers'][0]['price']
                    listing.rrp = rrp
                    db.session.add(listing)
                    db.session.commit()
                    app.logger.info(f"Found RRP: {rrp} for {listing.title}")
                return
            time.sleep(5) # Wait 5 seconds before checking again
    except requests.exceptions.RequestException as e:
        app.logger.error(f"Error calling PriceAPI: {e}")

def fetch_and_update_rrps():
    with app.app_context():
        listings_without_rrp = Listing.query.filter(Listing.rrp.is_(None)).all()
        for listing in listings_without_rrp:
            get_rrp_for_listing(listing)
