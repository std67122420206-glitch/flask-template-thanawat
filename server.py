from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
@app.route('/home')
def index():
    return render_template('index.html', title="My Home Page")

@app.route('/about')
def about():
    name = "Thenawat Saensuk"
    email = "std.67122420206@ubru.ac.rh"
    mobile = "062-672-7649"
    age = 50
    return render_template('about.html', title="About Us", name=name, email=email, mobile=mobile, age=age)

@app.route('/favorite_foods')
def favorite_foods():
    title = "Favorite Foods page"
    foods = ["ส้มตำ", "ก๋วยเตี๋ยวต้มยำ", "ลาบซี้น", "ไก่ทอด", "ลูกชิ้น"]
    return render_template('favorite_foods.html', title=title, foods=foods)

@app.route('/favorite_sports')
def favorite_sports():
    title = "Favorite Sports page"
    sports = ["บาสเกตบอล", "แบตมินตั้น", "ฟุตบอล", "เทนนิส", "ว่ายน้ำ"]
    return render_template('favorite_sports.html', title=title, sports=sports)

@app.route('/favorite_movie')
def favorite_movie():
    title = "Favorite movie page"
    sports = ["เร็ว..แรงทะลุนรก 5", "แปซิฟิค ริม สงครามอสูรเหล็ก", "ทรานส์ฟอร์มเมอร์ส 4", "เดอะ แฟลช", "กังฟูแพนด้า 4"]
    return render_template('favorite_sports.html', title=title, sports=sports)


if __name__ == '__main__':
    app.run(debug=True)