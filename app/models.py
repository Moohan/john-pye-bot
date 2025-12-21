from app import db

class Listing(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    price = db.Column(db.String(50), nullable=True)
    image_url = db.Column(db.String(255), nullable=True)
    listing_url = db.Column(db.String(255), nullable=True, unique=True)
    image_labels = db.Column(db.JSON, nullable=True)
    rrp = db.Column(db.String(50), nullable=True)

    def __repr__(self):
        return f'<Listing id={self.id} title={self.title} price={self.price} rrp={self.rrp} image_url={self.image_url} listing_url={self.listing_url} image_labels={self.image_labels}>'
