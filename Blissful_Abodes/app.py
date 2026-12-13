from flask import Flask, abort, render_template
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

ROOMS = [
    {"id":"ocean-suite","name":"Oceanview Suite","type":"Suite","price":289,"capacity":2,"size":"48 m²","tag":"Guest favourite","image":"https://images.unsplash.com/photo-1611892440504-42a792e24d32?auto=format&fit=crop&w=1200&q=85","description":"A light-filled suite with a private balcony, soaking tub, and thoughtful details throughout.","facilities":["Ocean view","Private balcony","Rain shower","High-speed Wi-Fi"]},
    {"id":"garden-room","name":"Garden Terrace Room","type":"Deluxe","price":198,"capacity":2,"size":"36 m²","tag":"Quiet retreat","image":"https://images.unsplash.com/photo-1617104678098-de229db51175?auto=format&fit=crop&w=1200&q=85","description":"A calm hideaway opening onto our tropical garden, designed for slow mornings and restorative evenings.","facilities":["Garden terrace","Queen bed","Rain shower","Breakfast included"]},
    {"id":"penthouse","name":"The Solstice Penthouse","type":"Penthouse","price":465,"capacity":4,"size":"92 m²","tag":"The signature stay","image":"https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=1200&q=85","description":"Our top-floor residence pairs sweeping coastline views with generous living space and a private plunge pool.","facilities":["Private plunge pool","Panoramic view","Lounge area","Personal host"]},
    {"id":"coastal-room","name":"Coastal King Room","type":"Classic","price":159,"capacity":2,"size":"30 m²","tag":"A little escape","image":"https://images.unsplash.com/photo-1618221195710-dd6b41faaea6?auto=format&fit=crop&w=1200&q=85","description":"Natural textures, a restful king bed, and warm coastal tones make this an inviting island base.","facilities":["King bed","Work desk","Rain shower","Garden view"]},
]

@app.route('/')
def index(): return render_template('index.html', rooms=ROOMS[:3])
@app.route('/rooms')
def rooms(): return render_template('rooms.html', rooms=ROOMS)
@app.route('/rooms/<room_id>')
def room_detail(room_id):
    room=next((x for x in ROOMS if x['id']==room_id),None)
    if not room: abort(404)
    return render_template('room_details.html',room=room)
@app.route('/about')
def about(): return render_template('about.html')
@app.route('/contact')
def contact(): return render_template('contact.html')
@app.route('/login')
def login(): return render_template('login.html')
@app.route('/register')
def register(): return render_template('register.html')
@app.route('/booking/<room_id>')
def booking(room_id):
    room=next((x for x in ROOMS if x['id']==room_id),None)
    if not room: abort(404)
    return render_template('booking.html',room=room)
@app.route('/dashboard')
def guest_dashboard(): return render_template('guest_dashboard.html')
@app.route('/staff')
def staff_dashboard(): return render_template('staff_dashboard.html')
@app.route('/admin')
def admin_dashboard(): return render_template('admin_dashboard.html')
@app.route('/profile')
def profile(): return render_template('profile.html')
@app.errorhandler(404)
def not_found(_): return render_template('errors/404.html'),404
@app.errorhandler(500)
def server_error(_): return render_template('errors/500.html'),500

if __name__=='__main__': app.run(debug=True)
