import os
import re
import json
from typing import List, Dict, Any, Optional
import docx
import PyPDF2
from io import BytesIO

class DocumentParser:
    """文档解析器，支持多种格式的文档解析"""
    
    def __init__(self):
        self.supported_formats = ['.txt', '.md', '.pdf', '.docx', '.doc']
    
    def parse_document(self, file_path: str, file_content: bytes = None) -> List[Dict[str, Any]]:
        """
        解析文档并提取题目
        
        Args:
            file_path: 文件路径
            file_content: 文件内容（字节）
            
        Returns:
            List[Dict]: 解析出的题目列表
        """
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext not in self.supported_formats:
            raise ValueError(f"不支持的文件格式: {file_ext}")
        
        # 提取文本内容
        if file_ext == '.txt':
            text = self._parse_txt(file_content)
        elif file_ext == '.md':
            text = self._parse_markdown(file_content)
        elif file_ext == '.pdf':
            text = self._parse_pdf(file_content)
        elif file_ext in ['.docx', '.doc']:
            text = self._parse_word(file_content)
        else:
            raise ValueError(f"不支持的文件格式: {file_ext}")
        
        # 解析题目
        questions = self._extract_questions(text)
        return questions
    
    def _parse_txt(self, file_content: bytes) -> str:
        """解析TXT文件"""
        try:
            return file_content.decode('utf-8')
        except UnicodeDecodeError:
            try:
                return file_content.decode('gbk')
            except UnicodeDecodeError:
                return file_content.decode('utf-8', errors='ignore')
    
    def _parse_markdown(self, file_content: bytes) -> str:
        """解析Markdown文件"""
        return self._parse_txt(file_content)
    
    def _parse_pdf(self, file_content: bytes) -> str:
        """解析PDF文件"""
        try:
            pdf_file = BytesIO(file_content)
            pdf_reader = PyPDF2.PdfReader(pdf_file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            raise ValueError(f"PDF解析失败: {str(e)}")
    
    def _parse_word(self, file_content: bytes) -> str:
        """解析Word文件"""
        try:
            doc_file = BytesIO(file_content)
            doc = docx.Document(doc_file)
            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
            return text
        except Exception as e:
            raise ValueError(f"Word文档解析失败: {str(e)}")
    
    def _extract_questions(self, text: str) -> List[Dict[str, Any]]:
        """
        从文本中提取题目
        
        Args:
            text: 文档文本内容
            
        Returns:
            List[Dict]: 题目列表
        """
        questions = []
        
        # 按行分割文本
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        
        i = 0
        while i < len(lines):
            question_data = self._parse_single_question(lines, i)
            if question_data:
                questions.append(question_data['question'])
                i = question_data['next_index']
            else:
                i += 1
        
        return questions
    
    def _parse_single_question(self, lines: List[str], start_index: int) -> Optional[Dict[str, Any]]:
        """
        解析单个题目
        
        Args:
            lines: 文本行列表
            start_index: 开始解析的行索引
            
        Returns:
            Dict: 包含题目信息和下一个解析位置的字典
        """
        if start_index >= len(lines):
            return None
        
        current_line = lines[start_index]
        
        # 检查是否是题目开始（包含题目编号或关键词）
        if not self._is_question_start(current_line):
            return None
        
        # 提取题目内容
        question_content = self._extract_question_content(current_line)
        if not question_content:
            return None
        
        # 查找选项和答案
        options = []
        answer = None
        explanation = ""
        next_index = start_index + 1
        
        # 解析选项
        while next_index < len(lines):
            line = lines[next_index]
            
            # 检查是否是选项
            option_match = re.match(r'^[A-Z][\.\)]\s*(.+)', line)
            if option_match:
                options.append(f"{option_match.group(0)}")
                next_index += 1
                continue
            
            # 检查是否是答案
            answer_match = re.match(r'^(?:答案|正确答案)[:：]\s*([A-Z]+)', line, re.IGNORECASE)
            if answer_match:
                answer = answer_match.group(1)
                next_index += 1
                continue
            
            # 检查是否是解析
            explanation_match = re.match(r'^(?:解析|解释|说明)[:：]\s*(.+)', line, re.IGNORECASE)
            if explanation_match:
                explanation = explanation_match.group(1)
                next_index += 1
                continue
            
            # 如果遇到下一个题目，停止解析
            if self._is_question_start(line):
                break
            
            next_index += 1
        
        # 确定题目类型
        question_type = self._determine_question_type(question_content, options)
        
        # 如果没有找到答案，尝试从选项中推断
        if not answer and options:
            answer = self._infer_answer(question_content, options)
        
        # 构建题目数据
        question_data = {
            'type': question_type,
            'content': question_content,
            'options': options if options else None,
            'answer': answer,
            'explanation': explanation,
            'difficulty': 1  # 默认难度
        }
        
        return {
            'question': question_data,
            'next_index': next_index
        }
    
    def _is_question_start(self, line: str) -> bool:
        """判断是否是题目开始"""
        # 匹配题目编号模式
        patterns = [
            r'^\d+[\.\)]\s*',  # 1. 或 1)
            r'^第\d+题',       # 第1题
            r'^题目\d*[:：]',   # 题目: 或 题目1:
            r'^问题\d*[:：]',   # 问题: 或 问题1:
            r'^\(\d+\)',      # (1)
        ]
        
        for pattern in patterns:
            if re.match(pattern, line):
                return True
        
        # 检查是否包含问号（可能是题目）
        if '？' in line or '?' in line:
            return True
        
        return False
    
    def _extract_question_content(self, line: str) -> str:
        """提取题目内容"""
        # 移除题目编号
        patterns = [
            r'^\d+[\.\)]\s*',
            r'^第\d+题[:：]?\s*',
            r'^题目\d*[:：]\s*',
            r'^问题\d*[:：]\s*',
            r'^\(\d+\)\s*',
        ]
        
        content = line
        for pattern in patterns:
            content = re.sub(pattern, '', content)
        
        return content.strip()
    
    def _determine_question_type(self, content: str, options: List[str]) -> str:
        """确定题目类型"""
        if not options:
            if '填空' in content or '______' in content or '___' in content:
                return 'fill_in_blank'
            elif any(keyword in content for keyword in ['简述', '论述', '分析', '说明']):
                return 'short_answer'
            elif any(keyword in content for keyword in ['对', '错', '正确', '错误', '是否']):
                return 'true_false'
            else:
                return 'short_answer'
        
        if len(options) == 2 and any(keyword in ''.join(options) for keyword in ['对', '错', '正确', '错误', '是', '否']):
            return 'true_false'
        elif len(options) > 2:
            # 检查是否是多选题
            if any(keyword in content for keyword in ['多选', '多项', '以下哪些', '哪几个']):
                return 'multiple_choice'
            else:
                return 'single_choice'
        else:
            return 'single_choice'
    
    def _infer_answer(self, content: str, options: List[str]) -> str:
        """推断答案（简单的启发式方法）"""
        # 这里可以实现更复杂的答案推断逻辑
        # 目前返回第一个选项作为默认答案
        if options:
            first_option = options[0]
            match = re.match(r'^([A-Z])[\.\)]\s*', first_option)
            if match:
                return match.group(1)
        return "A"  # 默认答案

