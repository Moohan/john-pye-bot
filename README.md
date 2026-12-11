# John Pye Auction Search

An experimental Flask app for searching a local catalogue of auction listings. It includes estimate and image-analysis features that depend on external providers. It is not an official John Pye app; confirm costs and listing details on the auction site rather than treating the estimates as authoritative.

## Project map

- `app/routes.py`: search, autocomplete and image-analysis routes.
- `app/models.py` and `migrations/`: the local listings database and schema history.
- `scraper.py` and `seed.py`: import pipeline for populating the catalogue.
- `app/utils.py`: cost estimates and optional provider lookups.

## Development status

This is a prototype, not a service to expose publicly. The entry point starts a scheduler when Flask imports the app, and running `main.py` enables debug mode. Inspect the source and use isolated fixtures before starting it with any real credentials or data. The app expects `EDENAI_API_KEY` and `PRICEAPI_API_KEY` for the corresponding optional provider features; never commit those values.

The [MIT licence](LICENSE) covers the original application source. The saved auction-page HTML and any third-party listing content are not relicensed here.
