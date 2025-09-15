from flask import Blueprint, jsonify, request, session
from src.models.user import QuestionBank, Question, UserAnswerRecord, WrongQuestion, db
import json
import random

practice_bp = Blueprint('practice', __name__)

def require_login():
    if 'user_id' not in session:
        return jsonify({'error': '请先登录'}), 401
    return None

@practice_bp.route('/question_banks/<int:bank_id>/practice', methods=['GET'])
def get_practice_questions(bank_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    question_bank = QuestionBank.query.filter_by(id=bank_id, user_id=user_id).first()
    
    if not question_bank:
        return jsonify({'error': '题库不存在'}), 404
    
    # 获取题库中的所有题目
    questions = Question.query.filter_by(question_bank_id=bank_id).all()
    
    if not questions:
        return jsonify({'error': '题库中没有题目'}), 404
    
    # 随机打乱题目顺序
    random.shuffle(questions)
    
    # 限制返回题目数量（可以根据需要调整）
    limit = request.args.get('limit', 10, type=int)
    questions = questions[:limit]
    
    return jsonify([question.to_dict() for question in questions])

@practice_bp.route('/questions/<int:question_id>/answer', methods=['POST'])
def submit_answer(question_id):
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
    user_answer = data.get('answer')
    
    if user_answer is None:
        return jsonify({'error': '答案不能为空'}), 400
    
    # 获取正确答案
    correct_answer = json.loads(question.answer)
    
    # 判断答案是否正确
    is_correct = False
    if question.type == 'single_choice':
        is_correct = user_answer == correct_answer
    elif question.type == 'multiple_choice':
        # 多选题需要完全匹配
        if isinstance(user_answer, list) and isinstance(correct_answer, list):
            is_correct = set(user_answer) == set(correct_answer)
    elif question.type == 'true_false':
        is_correct = user_answer == correct_answer
    elif question.type in ['fill_in_blank', 'short_answer']:
        # 对于填空题和简答题，可以进行简单的字符串比较
        if isinstance(correct_answer, list):
            is_correct = user_answer.strip().lower() in [ans.strip().lower() for ans in correct_answer]
        else:
            is_correct = user_answer.strip().lower() == correct_answer.strip().lower()
    
    # 记录答题记录
    answer_record = UserAnswerRecord(
        user_id=user_id,
        question_id=question_id,
        user_answer=json.dumps(user_answer),
        is_correct=is_correct
    )
    
    db.session.add(answer_record)
    
    # 如果答错了，添加到错题集
    if not is_correct:
        # 检查是否已经在错题集中
        existing_wrong = WrongQuestion.query.filter_by(
            user_id=user_id,
            question_id=question_id
        ).first()
        
        if not existing_wrong:
            wrong_question = WrongQuestion(
                user_id=user_id,
                question_id=question_id
            )
            db.session.add(wrong_question)
    
    db.session.commit()
    
    return jsonify({
        'is_correct': is_correct,
        'correct_answer': correct_answer,
        'explanation': question.explanation,
        'user_answer': user_answer
    })

@practice_bp.route('/user/records', methods=['GET'])
def get_user_records():
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    
    # 获取分页参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    # 查询答题记录
    records = UserAnswerRecord.query.filter_by(user_id=user_id)\
        .order_by(UserAnswerRecord.answered_at.desc())\
        .paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'records': [record.to_dict() for record in records.items],
        'total': records.total,
        'pages': records.pages,
        'current_page': page
    })

@practice_bp.route('/user/wrong_questions', methods=['GET'])
def get_wrong_questions():
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    
    # 获取错题集
    wrong_questions = WrongQuestion.query.filter_by(user_id=user_id)\
        .join(Question)\
        .order_by(WrongQuestion.added_at.desc())\
        .all()
    
    result = []
    for wrong_q in wrong_questions:
        question_dict = wrong_q.question.to_dict()
        question_dict['added_at'] = wrong_q.added_at.isoformat()
        result.append(question_dict)
    
    return jsonify(result)

@practice_bp.route('/user/wrong_questions/<int:question_id>', methods=['POST'])
def add_to_wrong_questions(question_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    
    # 检查题目是否存在且属于用户
    question = Question.query.join(QuestionBank).filter(
        Question.id == question_id,
        QuestionBank.user_id == user_id
    ).first()
    
    if not question:
        return jsonify({'error': '题目不存在'}), 404
    
    # 检查是否已经在错题集中
    existing_wrong = WrongQuestion.query.filter_by(
        user_id=user_id,
        question_id=question_id
    ).first()
    
    if existing_wrong:
        return jsonify({'message': '题目已在错题集中'}), 200
    
    # 添加到错题集
    wrong_question = WrongQuestion(
        user_id=user_id,
        question_id=question_id
    )
    
    db.session.add(wrong_question)
    db.session.commit()
    
    return jsonify({'message': '已添加到错题集'}), 201

@practice_bp.route('/user/wrong_questions/<int:question_id>', methods=['DELETE'])
def remove_from_wrong_questions(question_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    
    # 查找错题记录
    wrong_question = WrongQuestion.query.filter_by(
        user_id=user_id,
        question_id=question_id
    ).first()
    
    if not wrong_question:
        return jsonify({'error': '题目不在错题集中'}), 404
    
    db.session.delete(wrong_question)
    db.session.commit()
    
    return jsonify({'message': '已从错题集中移除'}), 200

