import os
import secrets
from flask import Flask, render_template, redirect, url_for
from flask_wtf import FlaskForm
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.engine import URL
from wtforms import StringField, SubmitField, DateField, SelectField
from wtforms.validators import DataRequired, Length
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

app.config['SECRET_KEY'] = os.environ.get(
    'SECRET_KEY', secrets.token_hex(32)
)

# 取得雲端資料庫連線網址
database_url = os.environ.get('DATABASE_URL')

if database_url:

    # 明確指定使用 psycopg2 驅動程式
    if database_url.startswith('postgres://'):
        database_url = database_url.replace(
            'postgres://', 'postgresql+psycopg2://', 1
        )
    elif database_url.startswith('postgresql://'):
        database_url = database_url.replace(
            'postgresql://', 'postgresql+psycopg2://', 1
        )

    app.config['SQLALCHEMY_DATABASE_URI'] = database_url

else:

    # 本機 PostgreSQL 資料庫
    app.config['SQLALCHEMY_DATABASE_URI'] = URL.create(
        'postgresql+psycopg2',
        username='postgres',
        password=os.environ.get('PGPASSWORD'),
        host='127.0.0.1',
        port=5432,
        database='my_hotel'
    )

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


# 旅客資料表
class Guest(db.Model):
    guest_id = db.Column(db.Integer, primary_key=True)
    guest_name = db.Column(db.String(255), nullable=False)
    contact_info = db.Column(db.String(255))


# 房間資料表
class Room(db.Model):
    room_number = db.Column(db.String(10), primary_key=True)
    room_type = db.Column(db.String(50))
    price_per_night = db.Column(db.Numeric(10, 2))
    max_guests = db.Column(db.Integer)


# 訂房資料表
class Booking(db.Model):
    booking_id = db.Column(db.Integer, primary_key=True)
    guest_id = db.Column(db.Integer, db.ForeignKey('guest.guest_id'))
    room_number = db.Column(db.String(10), db.ForeignKey('room.room_number'))
    check_in_date = db.Column(db.Date)
    check_out_date = db.Column(db.Date)
    total_price = db.Column(db.Numeric(10, 2))
    booking_date = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )


# 訂房表單
class BookingForm(FlaskForm):
    guest_name = StringField(
        'Guest Name',
        validators=[DataRequired(), Length(max=255)]
    )

    room_number = SelectField(
        'Room Number',
        validators=[DataRequired()]
    )

    check_in_date = DateField(
        'Check-In Date',
        format='%Y-%m-%d',
        validators=[DataRequired()]
    )

    check_out_date = DateField(
        'Check-Out Date',
        format='%Y-%m-%d',
        validators=[DataRequired()]
    )

    contact_info = StringField(
        'Contact Information',
        validators=[DataRequired(), Length(max=255)]
    )

    submit = SubmitField('Book Now')


# 首頁：查詢目前訂房狀態
@app.route('/')
def index():

    # 查詢所有訂房紀錄及對應房型
    bookings = db.session.query(Booking, Room).join(
        Room, Booking.room_number == Room.room_number
    ).order_by(Booking.booking_id.desc()).all()

    # 統計訂房紀錄數量
    total_bookings = Booking.query.count()

    # 統計房間數量
    total_rooms = Room.query.count()

    # 將資料傳送至首頁
    return render_template(
        'index.html',
        bookings=bookings,
        total_bookings=total_bookings,
        total_rooms=total_rooms
    )


# 訂房頁面
@app.route('/booking', methods=['GET', 'POST'])
def booking():
    form = BookingForm()

    # 從資料庫取得房間資訊
    rooms = Room.query.order_by(Room.room_number).all()

    form.room_number.choices = [
        (room.room_number, room.room_type)
        for room in rooms
    ]

    if form.validate_on_submit():

        # 檢查入住與退房日期
        if form.check_out_date.data <= form.check_in_date.data:
            form.check_out_date.errors.append(
                '退房日期必須晚於入住日期！'
            )
            return render_template('booking.html', form=form)

        # 新增旅客資料
        new_guest = Guest(
            guest_name=form.guest_name.data,
            contact_info=form.contact_info.data
        )

        db.session.add(new_guest)
        db.session.flush()

        # 計算住宿費用
        room = db.session.get(Room, form.room_number.data)

        nights = (
            form.check_out_date.data - form.check_in_date.data
        ).days

        total_price = room.price_per_night * nights

        # 新增訂房資料
        new_booking = Booking(
            guest_id=new_guest.guest_id,
            room_number=form.room_number.data,
            check_in_date=form.check_in_date.data,
            check_out_date=form.check_out_date.data,
            total_price=total_price
        )

        # 將訂房紀錄儲存至資料庫
        db.session.add(new_booking)
        db.session.commit()

        # 訂房成功後返回首頁
        return redirect(url_for('index'))

    return render_template('booking.html', form=form)


# 啟動 Flask 網站
if __name__ == '__main__':
    app.run(
        host='127.0.0.1',
        port=int(os.environ.get('PORT', 5005)),
        debug=False
    )
