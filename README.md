# BidSignal US

A US federal sales intelligence validation pilot for calibration and metrology businesses. Proposed price: $49 USD/month. No live payments or automatic fulfillment yet.

## Deploy on Render
Python runtime, build `pip install -r requirements.txt`, start `gunicorn --bind 0.0.0.0:$PORT app:app`, health check `/health`. Set `BIDSIGNAL_CONTACT_EMAIL` to the verified business inbox. Without this setting sample requests are disabled. This preview uses email links and does not store customer data on Render's ephemeral filesystem. Public records are illustrative, not live verified alerts. No secrets or customer records belong in this repository.

## Local run
`python app.py`
