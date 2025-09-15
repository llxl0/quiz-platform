// API基础URL
const API_BASE_URL = '/api';

// API请求工具函数
class ApiClient {
  constructor() {
    this.baseURL = API_BASE_URL;
  }

  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    const config = {
      credentials: 'include', // 包含cookies用于会话管理
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
      ...options,
    };

    try {
      const response = await fetch(url, config);
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || `HTTP error! status: ${response.status}`);
      }

      return data;
    } catch (error) {
      console.error('API request failed:', error);
      throw error;
    }
  }

  // 认证相关
  async register(username, password) {
    return this.request('/register', {
      method: 'POST',
      body: JSON.stringify({ username, password }),
    });
  }

  async login(username, password) {
    return this.request('/login', {
      method: 'POST',
      body: JSON.stringify({ username, password }),
    });
  }

  async logout() {
    return this.request('/logout', {
      method: 'POST',
    });
  }

  async getCurrentUser() {
    return this.request('/me');
  }

  // 题库管理
  async getQuestionBanks() {
    return this.request('/question_banks');
  }

  async createQuestionBank(name, description) {
    return this.request('/question_banks', {
      method: 'POST',
      body: JSON.stringify({ name, description }),
    });
  }

  async getQuestionBank(bankId) {
    return this.request(`/question_banks/${bankId}`);
  }

  async updateQuestionBank(bankId, name, description) {
    return this.request(`/question_banks/${bankId}`, {
      method: 'PUT',
      body: JSON.stringify({ name, description }),
    });
  }

  async deleteQuestionBank(bankId) {
    return this.request(`/question_banks/${bankId}`, {
      method: 'DELETE',
    });
  }

  // 题目管理
  async getQuestions(bankId) {
    return this.request(`/question_banks/${bankId}/questions`);
  }

  async addQuestion(bankId, questionData) {
    return this.request(`/question_banks/${bankId}/questions`, {
      method: 'POST',
      body: JSON.stringify(questionData),
    });
  }

  async updateQuestion(questionId, questionData) {
    return this.request(`/questions/${questionId}`, {
      method: 'PUT',
      body: JSON.stringify(questionData),
    });
  }

  async deleteQuestion(questionId) {
    return this.request(`/questions/${questionId}`, {
      method: 'DELETE',
    });
  }

  // 文档上传
  async uploadDocument(bankId, file) {
    const formData = new FormData();
    formData.append('file', file);

    return this.request(`/question_banks/${bankId}/upload`, {
      method: 'POST',
      headers: {}, // 让浏览器自动设置Content-Type
      body: formData,
    });
  }

  async confirmUpload(bankId, questions) {
    return this.request(`/question_banks/${bankId}/confirm_upload`, {
      method: 'POST',
      body: JSON.stringify({ questions }),
    });
  }

  async getSupportedFormats() {
    return this.request('/supported_formats');
  }

  // 刷题功能
  async getPracticeQuestions(bankId, limit = 10) {
    return this.request(`/question_banks/${bankId}/practice?limit=${limit}`);
  }

  async submitAnswer(questionId, answer) {
    return this.request(`/questions/${questionId}/answer`, {
      method: 'POST',
      body: JSON.stringify({ answer }),
    });
  }

  // 学习记录
  async getUserRecords(page = 1, perPage = 20) {
    return this.request(`/user/records?page=${page}&per_page=${perPage}`);
  }

  async getWrongQuestions() {
    return this.request('/user/wrong_questions');
  }

  async addToWrongQuestions(questionId) {
    return this.request(`/user/wrong_questions/${questionId}`, {
      method: 'POST',
    });
  }

  async removeFromWrongQuestions(questionId) {
    return this.request(`/user/wrong_questions/${questionId}`, {
      method: 'DELETE',
    });
  }
}

export const apiClient = new ApiClient();

