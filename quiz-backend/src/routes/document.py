from flask import Blueprint, jsonify, request, session
from werkzeug.utils import secure_filename
from src.models.user import QuestionBank, Question, db
from src.utils.document_parser import DocumentParser
import os
import json

document_bp = Blueprint('document', __name__)

def require_login():
    if 'user_id' not in session:
        return jsonify({'error': '请先登录'}), 401
    return None

# 允许的文件扩展名
ALLOWED_EXTENSIONS = {'.txt', '.md', '.pdf', '.docx', '.doc'}

def allowed_file(filename):
    return '.' in filename and \
           os.path.splitext(filename)[1].lower() in ALLOWED_EXTENSIONS

@document_bp.route('/question_banks/<int:bank_id>/upload', methods=['POST'])
def upload_document(bank_id):
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    
    # 检查题库是否存在且属于当前用户
    question_bank = QuestionBank.query.filter_by(id=bank_id, user_id=user_id).first()
    if not question_bank:
        return jsonify({'error': '题库不存在'}), 404
    
    # 检查是否有文件上传
    if 'file' not in request.files:
        return jsonify({'error': '没有选择文件'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': '没有选择文件'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'error': '不支持的文件格式'}), 400
    
    try:
        # 读取文件内容
        file_content = file.read()
        filename = secure_filename(file.filename)
        
        # 解析文档
        parser = DocumentParser()
        questions_data = parser.parse_document(filename, file_content)
        
        if not questions_data:
            return jsonify({'error': '未能从文档中解析出题目'}), 400
        
        # 返回解析结果供用户预览和编辑
        return jsonify({
            'message': f'成功解析出 {len(questions_data)} 道题目',
            'questions': questions_data,
            'filename': filename
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'文档解析失败: {str(e)}'}), 500

@document_bp.route('/question_banks/<int:bank_id>/confirm_upload', methods=['POST'])
def confirm_upload(bank_id):
    """确认并保存解析的题目"""
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    
    # 检查题库是否存在且属于当前用户
    question_bank = QuestionBank.query.filter_by(id=bank_id, user_id=user_id).first()
    if not question_bank:
        return jsonify({'error': '题库不存在'}), 404
    
    data = request.json
    questions_data = data.get('questions', [])
    
    if not questions_data:
        return jsonify({'error': '没有题目数据'}), 400
    
    try:
        saved_questions = []
        
        for question_data in questions_data:
            # 验证题目数据
            if not question_data.get('content'):
                continue
            
            # 创建题目对象
            question = Question(
                question_bank_id=bank_id,
                type=question_data.get('type', 'single_choice'),
                content=question_data['content'],
                options=json.dumps(question_data.get('options')) if question_data.get('options') else None,
                answer=json.dumps(question_data.get('answer')) if question_data.get('answer') else json.dumps('A'),
                explanation=question_data.get('explanation', ''),
                difficulty=question_data.get('difficulty', 1)
            )
            
            db.session.add(question)
            saved_questions.append(question)
        
        db.session.commit()
        
        return jsonify({
            'message': f'成功保存 {len(saved_questions)} 道题目',
            'saved_count': len(saved_questions)
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'保存题目失败: {str(e)}'}), 500

@document_bp.route('/question_banks/<int:bank_id>/batch_questions', methods=['POST'])
def add_batch_questions(bank_id):
    """批量添加题目（手动输入）"""
    auth_error = require_login()
    if auth_error:
        return auth_error
    
    user_id = session['user_id']
    
    # 检查题库是否存在且属于当前用户
    question_bank = QuestionBank.query.filter_by(id=bank_id, user_id=user_id).first()
    if not question_bank:
        return jsonify({'error': '题库不存在'}), 404
    
    data = request.json
    questions_data = data.get('questions', [])
    
    if not questions_data:
        return jsonify({'error': '没有题目数据'}), 400
    
    try:
        saved_questions = []
        
        for question_data in questions_data:
            # 验证必填字段
            if not question_data.get('content') or not question_data.get('answer'):
                continue
            
            question = Question(
                question_bank_id=bank_id,
                type=question_data.get('type', 'single_choice'),
                content=question_data['content'],
                options=json.dumps(question_data.get('options')) if question_data.get('options') else None,
                answer=json.dumps(question_data['answer']),
                explanation=question_data.get('explanation', ''),
                difficulty=question_data.get('difficulty', 1)
            )
            
            db.session.add(question)
            saved_questions.append(question)
        
        db.session.commit()
        
        return jsonify({
            'message': f'成功添加 {len(saved_questions)} 道题目',
            'questions': [q.to_dict() for q in saved_questions]
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': f'添加题目失败: {str(e)}'}), 500

@document_bp.route('/supported_formats', methods=['GET'])
def get_supported_formats():
    """获取支持的文件格式"""
    return jsonify({
        'formats': list(ALLOWED_EXTENSIONS),
        'description': {
            '.txt': '纯文本文件',
            '.md': 'Markdown文件',
            '.pdf': 'PDF文档',
            '.docx': 'Word文档（新版）',
            '.doc': 'Word文档（旧版）'
        }
    })

