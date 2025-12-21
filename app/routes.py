from flask import render_template, request, redirect, url_for, jsonify
from app import app, db
from app.models import Listing
from app.utils import calculate_total_cost, analyze_image

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search')
def search():
    query = request.args.get('q')
    if query:
        # Prioritize results where the query is in the title, then in the description, then in the image labels
        results = Listing.query.filter(
            Listing.title.contains(query) | Listing.description.contains(query) | Listing.image_labels.contains(query)
        ).all()

        # Sort results by match quality
        results.sort(key=lambda x: (
            1 if query.lower() in x.title.lower() else 0) + \
            (0.5 if query.lower() in x.description.lower() else 0) + \
            (0.2 if x.image_labels and any(query.lower() in label['label'].lower() for label in x.image_labels) else 0),
            reverse=True)
    else:
        results = []

    for item in results:
        item.total_cost, item.buyer_premium, item.vat = calculate_total_cost(item.price)

    return render_template('search_results.html', results=results, query=query)

@app.route('/analyze_images')
def analyze_images_route():
    app.logger.info("Starting image analysis...")
    listings = Listing.query.all()
    for listing in listings:
        if listing.image_url and not listing.image_labels:
            app.logger.info(f"Analyzing image for: {listing.title}")
            labels = analyze_image(listing.image_url)
            if labels:
                app.logger.info(f"Found labels: {labels}")
                listing.image_labels = labels
                db.session.add(listing)
    db.session.commit()
    app.logger.info("Image analysis complete.")
    return redirect(url_for('index'))

@app.route('/autocomplete')
def autocomplete():
    query = request.args.get('q')
    if query:
        results = Listing.query.filter(Listing.title.contains(query)).all()
        suggestions = [result.title for result in results]
        return jsonify(suggestions)
    return jsonify([])
