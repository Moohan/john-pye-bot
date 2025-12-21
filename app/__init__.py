import logging
from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_apscheduler import APScheduler

# Set up logging
logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s %(levelname)s %(message)s',
                    filename='app.log',
                    filemode='w')

app = Flask(__name__)
app.config.from_object(Config)
db = SQLAlchemy(app)
migrate = Migrate(app, db)

# Initialize APScheduler
scheduler = APScheduler()
scheduler.init_app(app)

# Schedule the seed_data function to run every 24 hours
@scheduler.task('interval', id='seed_db_job', hours=24)
def scheduled_seed_data():
    from seed import seed_data
    with app.app_context():
        seed_data()
        logging.info("Scheduled database seeding completed.")

@scheduler.task('interval', id='fetch_rrps_job', hours=1)
def scheduled_fetch_rrps():
    from app.utils import fetch_and_update_rrps
    with app.app_context():
        fetch_and_update_rrps()
        logging.info("Scheduled RRP fetching completed.")

scheduler.start()

from app import routes, models
