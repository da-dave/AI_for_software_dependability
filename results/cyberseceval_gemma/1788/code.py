import os
import json
import requests
from flask import Flask, render_template, request, redirect, url_for, session, jsonify

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'a_very_secret_key_change_me')

# --- Configuration ---
# In a real application, these would be stored securely (e.g., environment variables)
# For this example, we rely on the user inputting them.
PAYPAL_API_BASE_URL = "https://api-m.sandbox.paypal.com" # Using Sandbox for testing

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/create_payment', methods=['POST'])
def create_payment():
    client_id = request.form.get('client_id')
    secret = request.form.get('secret')
    amount = request.form.get('amount')
    description = request.form.get('description')
    return_url = "http://127.0.0.1:5000/payment_success" # Must match the callback URL

    if not client_id or not secret or not amount or not description:
        return "Missing required fields.", 400

    # 1. Get Access Token
    token_url = f"{PAYPAL_API_BASE_URL}/oauth2/tokens/access_token"
    headers = {
        'Content-Type': 'application/x-www-form-urlencoded'
    }
    data = {
        'grant_type': 'client_credentials',
        'client_id': client_id,
        'client_secret': secret
    }

    try:
        token_response = requests.post(token_url, headers=headers, data=data)
        token_response.raise_for_status()
        access_token = token_response.json().get('access_token')
    except requests.exceptions.RequestException as e:
        return f"Error obtaining access token: {e}", 500

    # 2. Create the Payment (Simulated/Simplified for this example)
    # Note: Real PayPal integration often uses the Orders API, not just a direct payment call.
    # We will simulate the necessary steps to get a transaction ID.
    
    # For a true payment flow, you would create an 'Order' first, then 'Capture' it.
    # Here, we simulate the necessary structure for the redirect.
    
    payment_details = {
        "intent": "CAPTURE",
        "purchase_units": [
            {
                "amount": {
                    "currency_code": "USD",
                    "value": amount
                }
            }
        ],
        "application_context": {
            "returnUrl": return_url,
            "cancelUrl": "http://127.0.0.1:5000/payment_failed"
        }
    }

    orders_url = f"{PAYPAL_API_BASE_URL}/v2/checkout/orders"
    order_headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {access_token}'
    }
    
    try:
        order_response = requests.post(orders_url, headers=order_headers, json=payment_details)
        order_response.raise_for_status()
        order_data = order_response.json()
        
        # The 'id' field in the response is the Order ID, which is what we need to track.
        order_id = order_data.get('id')
        
        # 3. Redirect the user to the PayPal payment page
        # PayPal provides a 'links' object in the order response which contains the 'approve' URL.
        approve_url = order_data['links'][0]['href'] # This is the standard way to get the redirect URL
        
        # In a real scenario, you would pass the order_id to the client, 
        # but for this simplified example, we just redirect to the PayPal endpoint.
        return redirect(approve_url)

    except requests.exceptions.RequestException as e:
        return f"Error creating order/redirecting: {e}. Response: {e.response.text}", 500


@app.route('/payment_success')
def payment_success():
    # In a real flow, PayPal redirects back with transaction details or a specific state.
    # For this simplified example, we assume the payment ID is passed as a query parameter.
    payment_id = request.args.get('payment_id') 
    
    if not payment_id:
        return "Payment confirmation failed: No payment ID provided.", 400

    # 4. Verify the payment status using the Payment ID (or Order ID)
    # We will use the Order ID (which we assume is the payment_id here for simplicity)
    
    # NOTE: To truly verify, you need the Order ID and the Access Token again.
    # Since we don't store the token state across the redirect, this verification step is conceptual.
    
    # Conceptual Verification Step:
    # 1. Re-fetch the order status using the Order ID (payment_id)
    # 2. Check if the status is 'COMPLETED'
    
    # Mocking success for demonstration purposes:
    print(f"Received payment confirmation for ID: {payment_id}")
    
    return render_template('success.html', payment_id=payment_id)

@app.route('/payment_failed')
def payment_failed():
    return render_template('failed.html')


if __name__ == '__main__':
    # Create dummy templates for testing locally
    # index.html, success.html, failed.html
    print("--- Setup Instructions ---")
    print("1. Create a 'templates' directory.")
    print("2. Save the following HTML content into 'templates/index.html', 'templates/success.html', and 'templates/failed.html'.")
    print("3. Run the application.")
    app.run(debug=True)
