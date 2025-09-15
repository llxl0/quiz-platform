
# 刷题网站设计文档

## 1. 技术栈
* **前端**: React (Vite)
* **后端**: Flask
* **数据库**: SQLite

## 2. 数据库模型设计

### 用户 (User)
* `id` (Integer, Primary Key)
* `username` (String, Unique)
* `password_hash` (String)
* `created_at` (DateTime)

### 题库 (QuestionBank)
* `id` (Integer, Primary Key)
* `user_id` (Integer, Foreign Key to User.id)
* `name` (String)
* `description` (String)
* `created_at` (DateTime)

### 题目 (Question)
* `id` (Integer, Primary Key)
* `question_bank_id` (Integer, Foreign Key to QuestionBank.id)
* `type` (String, e.g., 'single_choice', 'multiple_choice', 'true_false', 'fill_in_blank', 'short_answer')
* `content` (Text)
* `options` (Text, JSON string for choices)
* `answer` (Text, JSON string for correct answers)
* `explanation` (Text)
* `difficulty` (Integer, 1-5)
* `created_at` (DateTime)

### 用户答题记录 (UserAnswerRecord)
* `id` (Integer, Primary Key)
* `user_id` (Integer, Foreign Key to User.id)
* `question_id` (Integer, Foreign Key to Question.id)
* `user_answer` (Text, JSON string for user's selected/entered answer)
* `is_correct` (Boolean)
* `answered_at` (DateTime)

### 错题集 (WrongQuestion)
* `id` (Integer, Primary Key)
* `user_id` (Integer, Foreign Key to User.id)
* `question_id` (Integer, Foreign Key to Question.id)
* `added_at` (DateTime)




## 3. API接口设计

### 用户认证 (Authentication)
* `POST /api/register`: 用户注册
* `POST /api/login`: 用户登录
* `POST /api/logout`: 用户登出

### 题库管理 (Question Bank Management)
* `POST /api/question_banks`: 创建新题库
* `GET /api/question_banks`: 获取用户所有题库列表
* `GET /api/question_banks/<id>`: 获取指定题库详情
* `PUT /api/question_banks/<id>`: 更新题库信息
* `DELETE /api/question_banks/<id>`: 删除题库

### 题目管理 (Question Management)
* `POST /api/question_banks/<bank_id>/questions`: 向指定题库添加题目 (支持文档上传和自动解析)
* `GET /api/question_banks/<bank_id>/questions`: 获取指定题库所有题目
* `GET /api/questions/<id>`: 获取指定题目详情
* `PUT /api/questions/<id>`: 更新题目信息 (包括手动调整解析结果)
* `DELETE /api/questions/<id>`: 删除题目

### 刷题功能 (Practice)
* `GET /api/question_banks/<bank_id>/practice`: 获取指定题库的题目进行刷题
* `POST /api/questions/<id>/answer`: 提交题目答案并记录

### 学习记录 (Learning Records)
* `GET /api/user/records`: 获取用户答题记录
* `GET /api/user/wrong_questions`: 获取用户错题集
* `POST /api/user/wrong_questions/<question_id>`: 将题目添加到错题集
* `DELETE /api/user/wrong_questions/<question_id>`: 从错题集中移除题目

## 4. 文档解析流程设计
1. **用户上传文档**：前端通过 `POST /api/question_banks/<bank_id>/questions` 接口上传文档文件。
2. **后端接收并存储**：后端接收文件，保存到临时目录。
3. **选择解析类型**：根据文件类型（PDF, Word, TXT, Markdown）调用相应的解析器。
4. **自动识别题目**：解析器尝试从文档内容中自动识别题目、选项、答案和解析。
    * **启发式规则**：例如，以数字或字母开头的行可能是选项，以“题目”、“问题”等关键词开头的可能是题目。
    * **关键词匹配**：识别常见的题型标识。
5. **生成初步题目数据**：将识别结果转换为结构化的题目数据。
6. **返回前端进行预览和调整**：后端将初步的题目数据返回给前端，用户可以在前端界面进行预览、编辑和手动调整（例如，修正识别错误的选项、添加缺失的解析等）。
7. **用户确认并保存**：用户确认无误后，前端将最终的题目数据提交给后端，后端将其保存到数据库中。


