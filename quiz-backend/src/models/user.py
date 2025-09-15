from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关系
    question_banks = db.relationship('QuestionBank', backref='user', lazy=True, cascade='all, delete-orphan')
    answer_records = db.relationship('UserAnswerRecord', backref='user', lazy=True, cascade='all, delete-orphan')
    wrong_questions = db.relationship('WrongQuestion', backref='user', lazy=True, cascade='all, delete-orphan')

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class QuestionBank(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关系
    questions = db.relationship('Question', backref='question_bank', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<QuestionBank {self.name}>'

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'description': self.description,
            'question_count': len(self.questions),
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Question(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    question_bank_id = db.Column(db.Integer, db.ForeignKey('question_bank.id'), nullable=False)
    type = db.Column(db.String(50), nullable=False)  # single_choice, multiple_choice, true_false, fill_in_blank, short_answer
    content = db.Column(db.Text, nullable=False)
    options = db.Column(db.Text)  # JSON string for choices
    answer = db.Column(db.Text, nullable=False)  # JSON string for correct answers
    explanation = db.Column(db.Text)
    difficulty = db.Column(db.Integer, default=1)  # 1-5
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关系
    answer_records = db.relationship('UserAnswerRecord', backref='question', lazy=True, cascade='all, delete-orphan')
    wrong_questions = db.relationship('WrongQuestion', backref='question', lazy=True, cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Question {self.id}>'

    def to_dict(self):
        import json
        return {
            'id': self.id,
            'question_bank_id': self.question_bank_id,
            'type': self.type,
            'content': self.content,
            'options': json.loads(self.options) if self.options else None,
            'answer': json.loads(self.answer) if self.answer else None,
            'explanation': self.explanation,
            'difficulty': self.difficulty,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class UserAnswerRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    user_answer = db.Column(db.Text, nullable=False)  # JSON string for user's selected/entered answer
    is_correct = db.Column(db.Boolean, nullable=False)
    answered_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<UserAnswerRecord {self.id}>'

    def to_dict(self):
        import json
        return {
            'id': self.id,
            'user_id': self.user_id,
            'question_id': self.question_id,
            'user_answer': json.loads(self.user_answer) if self.user_answer else None,
            'is_correct': self.is_correct,
            'answered_at': self.answered_at.isoformat() if self.answered_at else None
        }

class WrongQuestion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    question_id = db.Column(db.Integer, db.ForeignKey('question.id'), nullable=False)
    added_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<WrongQuestion {self.id}>'

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'question_id': self.question_id,
            'added_at': self.added_at.isoformat() if self.added_at else None
        }

