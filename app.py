from flask import Flask, render_template_string

app = Flask(__name__)

# Luxury Menu Data
luxury_coffees = [
    {"id": 1, "name": "Gold Leaf Cappuccino", "price": 24.99, "description": "Single-origin Ethiopian Yirgacheffe with 24k edible gold leaf", "emoji": "☕🌟", "category": "signature"},
    {"id": 2, "name": "Black Truffle Latte", "price": 32.99, "description": "Italian espresso infused with French black truffle essence", "emoji": "🍄☕", "category": "premium"},
    {"id": 3, "name": "Saffron Rose Ottoman", "price": 28.99, "description": "Persian saffron threads with organic rose petal syrup", "emoji": "🌹🇮🇷", "category": "signature"},
    {"id": 4, "name": "Diamond Cold Brew", "price": 22.99, "description": "72-hour steeped Jamaican Blue Mountain with Himalayan salt rim", "emoji": "💎❄️", "category": "premium"},
    {"id": 5, "name": "Vintage Barrel-Aged", "price": 36.99, "description": "Whiskey barrel-aged Brazilian Santos, served in crystal", "emoji": "🛢️👑", "category": "luxury"}
]

# Luxury CSS
luxury_css = """
<style>
    body {
        font-family: Arial;
        margin: 0;
        padding: 0;
        background: #0a0a0a;
        color: #e8e8e8;
        text-align: center;
    }
    .luxury-hero {
        background: linear-gradient(135deg, #1a1a1a, #2d1b0e);
        min-height: 100vh;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .hero-content h1 {
        font-size: 4rem;
        background: linear-gradient(45deg, #D4AF37, #FFD700);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    .luxury-btn {
        background: linear-gradient(45deg, #D4AF37, #FFD700);
        color: #1a1a1a;
        padding: 15px 30px;
        border-radius: 25px;
        text-decoration: none;
        font-weight: bold;
        margin: 10px;
    }
</style>
"""

# Homepage
index_html = luxury_css + """
<div class="luxury-hero">
    <div class="hero-content">
        <h1>HSM LUXURY CAFE</h1>
        <p style="color: #b8b8b8; font-size: 1.2em;">Premium Coffee Experience</p>
        <a href="/menu" class="luxury-btn">VIEW MENU</a>
    </div>
</div>
"""

# Menu page - FIXED TEMPLATE
def get_menu_html():
    menu_items = ""
    for coffee in luxury_coffees:
        menu_items += f"""
        <div style="background: #1a1a1a; border: 1px solid #333; padding: 20px; margin: 15px; border-radius: 10px;">
            <div style="font-size: 2em;">{coffee['emoji']}</div>
            <h3 style="color: #D4AF37;">{coffee['name']}</h3>
            <div style="color: #FFD700; font-size: 1.5em;">${coffee['price']}</div>
            <p style="color: #b8b8b8;">{coffee['description']}</p>
        </div>
        """
    
    return luxury_css + f"""
    <div style="padding: 50px;">
        <h1 style="color: #D4AF37;">OUR LUXURY MENU</h1>
        {menu_items}
        <a href="/" class="luxury-btn">BACK HOME</a>
    </div>
    """

@app.route('/')
def home():
    return render_template_string(index_html)

@app.route('/menu')
def menu():
    return render_template_string(get_menu_html())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)