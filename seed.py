from app import app, db
from app.models import Listing

def seed_data():
    with app.app_context():
        # Clear existing data
        Listing.query.delete()

        # Add some sample listings
        listings = [
            Listing(
                title="Apple MacBook Pro 16-inch",
                description="A powerful laptop with a stunning Retina display.",
                price="£1,500",
                image_url="https://placehold.co/600x400/EEE/31343C?text=MacBook+Pro",
                listing_url="https://www.johnpye.co.uk/auctions/apple-macbook-pro-16-inch-1/",
                image_labels=None,
                rrp="2399.00"
            ),
            Listing(
                title="Sony WH-1000XM4 Wireless Headphones",
                description="Industry-leading noise canceling with exceptional sound quality.",
                price="£250",
                image_url="https://placehold.co/600x400/EEE/31343C?text=Sony+Headphones",
                listing_url="https://www.johnpye.co.uk/auctions/sony-wh-1000xm4-wireless-headphones-1/",
                image_labels=None,
                rrp="349.00"
            ),
            Listing(
                title="Dell UltraSharp U2721DE 27-inch Monitor",
                description="A 27-inch QHD monitor with vibrant colors and USB-C connectivity.",
                price="£300",
                image_url="https://placehold.co/600x400/EEE/31343C?text=Dell+Monitor",
                listing_url="https://www.johnpye.co.uk/auctions/dell-ultrasharp-u2721de-27-inch-monitor-1/",
                image_labels=None,
                rrp="499.00"
            ),
            Listing(
                title="Dyson V11 Absolute Cordless Vacuum Cleaner",
                description="The most powerful, intelligent cordless vacuum.",
                price="£400",
                image_url="https://placehold.co/600x400/EEE/31343C?text=Dyson+Vacuum",
                listing_url="https://www.johnpye.co.uk/auctions/dyson-v11-absolute-cordless-vacuum-cleaner-1/",
                image_labels=None,
                rrp="599.00"
            ),
        ]

        db.session.bulk_save_objects(listings)
        db.session.commit()
        print("Database seeded with sample data.")

if __name__ == '__main__':
    seed_data()
