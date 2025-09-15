from flask import Blueprint, jsonify, request, session
from src.models.user import QuestionBank, Question, db
import json

question_bank_bp = Blueprint('question_bank', __name__)

def require_login():
    if 'user_id' not in session:
        return jsonify({'error': '请先登录'}), 401
    return None

@question_bank_bp.route('/question_banks', methods=['GET'])
def get_question_banks():
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    question_banks = QuestionBank.query.filter_by(user_id=user_id).all()
    return jsonify([bank.to_dict() for bank in question_banks])

@question_bank_bp.route('/question_banks', methods=['POST'])
def create_question_bank():
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    data = request.json
    name = data.get('name')
    description = data.get('description', '')
    
    if not name:
        return jsonify({'error': '题库名称不能为空'}), 400
    
    user_id = session['user_id']
    question_bank = QuestionBank(
        user_id=user_id,
        name=name,
        description=description
    )
    
    db.session.add(question_bank)
    db.session.commit()
    
    return jsonify(question_bank.to_dict()), 201

@question_bank_bp.route('/question_banks/<int:bank_id>', methods=['GET'])
def get_question_bank(bank_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    question_bank = QuestionBank.query.filter_by(id=bank_id, user_id=user_id).first()
    
    if not question_bank:
        return jsonify({'error': '题库不存在'}), 404
    
    return jsonify(question_bank.to_dict())

@question_bank_bp.route('/question_banks/<int:bank_id>', methods=['PUT'])
def update_question_bank(bank_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    question_bank = QuestionBank.query.filter_by(id=bank_id, user_id=user_id).first()
    
    if not question_bank:
        return jsonify({'error': '题库不存在'}), 404
    
    data = request.json
    question_bank.name = data.get('name', question_bank.name)
    question_bank.description = data.get('description', question_bank.description)
    
    db.session.commit()
    return jsonify(question_bank.to_dict())

@question_bank_bp.route('/question_banks/<int:bank_id>', methods=['DELETE'])
def delete_question_bank(bank_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    question_bank = QuestionBank.query.filter_by(id=bank_id, user_id=user_id).first()
    
    if not question_bank:
        return jsonify({'error': '题库不存在'}), 404
    
    db.session.delete(question_bank)
    db.session.commit()
    
    return '', 204

@question_bank_bp.route('/question_banks/<int:bank_id>/questions', methods=['GET'])
def get_questions(bank_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    question_bank = QuestionBank.query.filter_by(id=bank_id, user_id=user_id).first()
    
    if not question_bank:
        return jsonify({'error': '题库不存在'}), 404
    
    questions = Question.query.filter_by(question_bank_id=bank_id).all()
    return jsonify([question.to_dict() for question in questions])

@question_bank_bp.route('/question_banks/<int:bank_id>/questions', methods=['POST'])
def add_question(bank_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    question_bank = QuestionBank.query.filter_by(id=bank_id, user_id=user_id).first()
    
    if not question_bank:
        return jsonify({'error': '题库不存在'}), 404
    
    data = request.json
    question_type = data.get('type')
    content = data.get('content')
    options = data.get('options')
    answer = data.get('answer')
    explanation = data.get('explanation', '')
    difficulty = data.get('difficulty', 1)
    
    if not question_type or not content or not answer:
        return jsonify({'error': '题目类型、内容和答案不能为空'}), 400
    
    question = Question(
        question_bank_id=bank_id,
        type=question_type,
        content=content,
        options=json.dumps(options) if options else None,
        answer=json.dumps(answer),
        explanation=explanation,
        difficulty=difficulty
    )
    
    db.session.add(question)
    db.session.commit()
    
    return jsonify(question.to_dict()), 201

@question_bank_bp.route('/questions/<int:question_id>', methods=['GET'])
def get_question(question_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    question = Question.query.join(QuestionBank).filter(
        Question.id == question_id,
        QuestionBank.user_id == user_id
    ).first()
    
    if not question:
        return jsonify({'error': '题目不存在'}), 404
    
    return jsonify(question.to_dict())

@question_bank_bp.route('/questions/<int:question_id>', methods=['PUT'])
def update_question(question_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    question = Question.query.join(QuestionBank).filter(
        Question.id == question_id,
        QuestionBank.user_id == user_id
    ).first()
    
    if not question:
        return jsonify({'error': '题目不存在'}), 404
    
    data = request.json
    question.type = data.get('type', question.type)
    question.content = data.get('content', question.content)
    question.options = json.dumps(data.get('options')) if data.get('options') else question.options
    question.answer = json.dumps(data.get('answer')) if data.get('answer') else question.answer
    question.explanation = data.get('explanation', question.explanation)
    question.difficulty = data.get('difficulty', question.difficulty)
    
    db.session.commit()
    return jsonify(question.to_dict())

@question_bank_bp.route('/questions/<int:question_id>', methods=['DELETE'])
def delete_question(question_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    question = Question.query.join(QuestionBank).filter(
        Question.id == question_id,
        QuestionBank.user_id == user_id
    ).first()
    
    if not question:
        return jsonify({'error': '题目不存在'}), 404
    
    db.session.delete(question)
    db.session.commit()
    
    return '', 204

