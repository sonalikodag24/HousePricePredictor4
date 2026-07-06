import os
from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
UPLOAD_FOLDER = os.path.join(os.getcwd(), 'static', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username and password:
            return redirect(url_for('dashboard'))
        return "Invalid Login"

    return render_template("login.html")


# =====================================================
# DASHBOARD
# =====================================================

@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")


# =====================================================
# BUY PAGE
# =====================================================

@app.route('/buy', methods=['GET', 'POST'])
def buy():

    if request.method == 'GET':
        return render_template("buy.html")

    city = request.form.get('city')
    budget = request.form.get('budget')
    bhk = request.form.get('bhk')

    if not city or not budget or not bhk:
        return "Please Fill All Fields"

    try:
        budget = float(budget)
    except:
        return "Invalid Budget"

    city_model = {
        "mumbai": 40,
        "delhi": 30,
        "bangalore": 25,
        "pune": 20
    }

    market = city_model.get(city.lower(), 20)

    status = "SUITABLE" if budget >= market else "LOW BUDGET"

    result = f"""
🏠 BUY HOUSE RESULT

City: {city.title()}

Budget: ₹{budget} Lakhs

BHK: {bhk}

Market Price: ₹{market} Lakhs

Status: {status}
"""

    return render_template(
        "buy_result.html",
        suggestion=result
    )


# =====================================================
# RENT PAGE
# =====================================================

@app.route('/rent', methods=['GET', 'POST'])
def rent():

    if request.method == 'GET':
        return render_template("rent.html")

    action = request.form.get("action")

    # ================= TENANT =================

    if action == "tenant":

        city = request.form.get('city')
        rent_amount = request.form.get('rent')
        bhk = request.form.get('bhk')

        try:
            rent_amount = float(rent_amount)
        except:
            return "Invalid Rent"

        market = {
            "mumbai": 35,
            "delhi": 28,
            "bangalore": 22,
            "pune": 18
        }

        base = market.get(city.lower(), 20)

        status = (
            "CHEAP"
            if rent_amount < base
            else "EXPENSIVE"
            if rent_amount > base
            else "FAIR"
        )

        result = f"""
🏠 RENT RESULT

City: {city.title()}

BHK: {bhk}

Your Rent: ₹{rent_amount}K/month

Market Rent: ₹{base}K/month

Status: {status}
"""

        return render_template(
            "rent_result.html",
            suggestion=result
        )

    # ================= OWNER =================

    elif action == "owner":

        owner_name = request.form.get('owner_name')
        city = request.form.get('city')
        room_area = request.form.get('room_area')
        contact = request.form.get('contact')
        rent_amount = request.form.get('expected_rent')

        image = request.files.get('house_image')

        filename = None

        if image and image.filename != "":

            filename = image.filename

            path = os.path.join(
                app.config['UPLOAD_FOLDER'],
                filename
            )

            image.save(path)

        result = f"""
🏠 OWNER LISTING

Owner: {owner_name}

City: {city.title()}

Area: {room_area}

Rent: ₹{rent_amount}K/month

Contact: {contact}

Status: Listed Successfully
"""

        return render_template(
            "rent_result.html",
            suggestion=result,
            image=filename
        )

    return "Invalid Request"


# =====================================================
# SELL PAGE
# =====================================================

@app.route('/sell', methods=['GET', 'POST'])
def sell():

    if request.method == 'GET':
        return render_template("sell.html")

    #FORM DATA

    seller_name = request.form.get('seller_name')
    contact = request.form.get('contact')
    city = request.form.get('city')
    rooms = request.form.get('rooms')
    bathrooms = request.form.get('bathrooms')
    balcony = request.form.get('balcony')
    sqft = request.form.get('sqft')
    furnished = request.form.get('furnished')
    price = request.form.get('price')

    #VALIDATION

    try:

        sqft = int(sqft)
        price = float(price)

        if sqft < 300:
            return "Square Feet Must Be Minimum 300"

    except:
        return "Invalid Input"

    #IMAGE

    image = request.files.get('house_image')

    filename = None

    if image and image.filename != "":

        filename = image.filename

        path = os.path.join(
            app.config['UPLOAD_FOLDER'],
            filename
        )

        image.save(path)

#RESULT

    result = f"""
🏠 HOUSE SELL DETAILS

Seller Name: {seller_name}

Contact Number: {contact}

City: {city.title()}

Rooms: {rooms}

Bathrooms: {bathrooms}

Balcony: {balcony}

Square Feet: {sqft}

Furnished Status: {furnished}

Expected Price:
₹ {price} Lakhs

Status: House Listed Successfully
"""

    return render_template(
        "sell_result.html",
        suggestion=result,
        image=filename
    )
# RUN APP
if __name__ == '__main__':
    app.run(debug=True)