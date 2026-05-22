from flask_sqlalchemy import SQLAlchemy
from flask import Flask

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'flask_alchemy'
    id = db.Column(db.Integer, primary_key = True)
    name= db.Column(db.String(100), nullable = False , unique = True)
    email = db.Column(db.String(100), nullable = False , unique = True)

    def to_dict(self):
        return {
            "id" : self.id,
            "name" : self.name,
           " email" : self.email
        }