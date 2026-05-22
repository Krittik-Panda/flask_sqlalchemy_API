from flask import Flask , jsonify , request
from config import Config
from model import User ,db

app = Flask(__name__)

app.config.from_object(Config) # or can use : app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://user:pass@localhost/db"
db.init_app(app) # binding happens later 
# or can use :  db = SQLAlchemy(app) -> instant binding not good for large system

@app.route('/users', methods= ['GET'])
def users():
    userr = User.query.all()
    return jsonify([user.to_dict() for user in userr])


@app.route('/users',methods = ['POST'])
def create_user():
    data = request.get_json()
    new_user = User(name= data['name'] , email = data['email'])
    db.session.add(new_user)
    db.session.commit()
    return jsonify(new_user.to_dict()) ,201




if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # create table 
    app.run(debug= True, port = 5000) #  if dont specify port by default it takes 5000