from app import create_app, db, models

app = create_app()

with app.app_context():
    db.create_all() # Database creation


if __name__ == '__main__':
    app.run(debug=True)
