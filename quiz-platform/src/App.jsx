import { useState, useEffect } from 'react'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Input } from '@/components/ui/input.jsx'
import { Label } from '@/components/ui/label.jsx'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs.jsx'
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog.jsx'
import { BookOpen, Upload, Brain, BarChart3, User, LogOut, Plus, FileText, CheckCircle, AlertCircle } from 'lucide-react'
import { apiClient } from './utils/api.js'
import './App.css'

// 登录/注册组件
function AuthPage({ onLogin }) {
  const [isLogin, setIsLogin] = useState(true)
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!username || !password) {
      setError('用户名和密码不能为空')
      return
    }

    setLoading(true)
    setError('')

    try {
      if (isLogin) {
        await apiClient.login(username, password)
      } else {
        await apiClient.register(username, password)
      }
      onLogin(username)
    } catch (error) {
      setError(error.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex items-center justify-center p-4">
      <Card className="w-full max-w-md">
        <CardHeader className="text-center">
          <CardTitle className="text-2xl font-bold text-gray-900">智能刷题平台</CardTitle>
          <CardDescription>个性化学习助手</CardDescription>
        </CardHeader>
        <CardContent>
          <Tabs value={isLogin ? "login" : "register"} onValueChange={(value) => setIsLogin(value === "login")}>
            <TabsList className="grid w-full grid-cols-2">
              <TabsTrigger value="login">登录</TabsTrigger>
              <TabsTrigger value="register">注册</TabsTrigger>
            </TabsList>
            <TabsContent value="login" className="space-y-4">
              <form onSubmit={handleSubmit} className="space-y-4">
                {error && (
                  <div className="flex items-center space-x-2 text-red-600 text-sm">
                    <AlertCircle className="h-4 w-4" />
                    <span>{error}</span>
                  </div>
                )}
                <div className="space-y-2">
                  <Label htmlFor="username">用户名</Label>
                  <Input
                    id="username"
                    type="text"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    placeholder="请输入用户名"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label htmlFor="password">密码</Label>
                  <Input
                    id="password"
                    type="password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder="请输入密码"
                    required
                  />
                </div>
                <Button type="submit" className="w-full" disabled={loading}>
                  {loading ? '登录中...' : '登录'}
                </Button>
              </form>
            </TabsContent>
            <TabsContent value="register" className="space-y-4">
              <form onSubmit={handleSubmit} className="space-y-4">
                {error && (
                  <div className="flex items-center space-x-2 text-red-600 text-sm">
                    <AlertCircle className="h-4 w-4" />
                    <span>{error}</span>
                  </div>
                )}
                <div className="space-y-2">
                  <Label htmlFor="reg-username">用户名</Label>
                  <Input
                    id="reg-username"
                    type="text"
                    value={username}
                    onChange={(e) => setUsername(e.target.value)}
                    placeholder="请输入用户名"
                    required
                  />
                </div>
                <div className="space-y-2">
                  <Label htmlFor="reg-password">密码</Label>
                  <Input
                    id="reg-password"
                    type="password"
                    value={password}
                    onChange={(e) => setPassword(e.target.value)}
                    placeholder="请输入密码"
                    required
                  />
                </div>
                <Button type="submit" className="w-full" disabled={loading}>
                  {loading ? '注册中...' : '注册'}
                </Button>
              </form>
            </TabsContent>
          </Tabs>
        </CardContent>
      </Card>
    </div>
  )
}

// 导航栏组件
function Navbar({ user, onLogout }) {
  return (
    <nav className="bg-white shadow-sm border-b">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            <BookOpen className="h-8 w-8 text-blue-600" />
            <span className="ml-2 text-xl font-bold text-gray-900">智能刷题平台</span>
          </div>
          <div className="flex items-center space-x-4">
            <div className="flex items-center space-x-2">
              <User className="h-5 w-5 text-gray-500" />
              <span className="text-gray-700">{user}</span>
            </div>
            <Button variant="outline" size="sm" onClick={onLogout}>
              <LogOut className="h-4 w-4 mr-2" />
              退出
            </Button>
          </div>
        </div>
      </div>
    </nav>
  )
}

// 创建题库对话框
function CreateBankDialog({ onCreateBank }) {
  const [open, setOpen] = useState(false)
  const [name, setName] = useState('')
  const [description, setDescription] = useState('')
  const [loading, setLoading] = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!name) return

    setLoading(true)
    try {
      await apiClient.createQuestionBank(name, description)
      onCreateBank()
      setOpen(false)
      setName('')
      setDescription('')
    } catch (error) {
      alert('创建题库失败：' + error.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogTrigger asChild>
        <Button>
          <Plus className="h-4 w-4 mr-2" />
          创建题库
        </Button>
      </DialogTrigger>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>创建新题库</DialogTitle>
          <DialogDescription>
            创建一个新的题库来组织您的题目
          </DialogDescription>
        </DialogHeader>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="space-y-2">
            <Label htmlFor="bank-name">题库名称</Label>
            <Input
              id="bank-name"
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="请输入题库名称"
              required
            />
          </div>
          <div className="space-y-2">
            <Label htmlFor="bank-description">题库描述</Label>
            <Input
              id="bank-description"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              placeholder="请输入题库描述（可选）"
            />
          </div>
          <div className="flex justify-end space-x-2">
            <Button type="button" variant="outline" onClick={() => setOpen(false)}>
              取消
            </Button>
            <Button type="submit" disabled={loading}>
              {loading ? '创建中...' : '创建'}
            </Button>
          </div>
        </form>
      </DialogContent>
    </Dialog>
  )
}

// 题库列表组件
function QuestionBankList({ questionBanks, onSelectBank, onCreateBank, onRefresh }) {
  return (
    <div className="space-y-4">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold text-gray-900">我的题库</h2>
        <CreateBankDialog onCreateBank={onRefresh} />
      </div>
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        {questionBanks.map((bank) => (
          <Card key={bank.id} className="cursor-pointer hover:shadow-md transition-shadow" onClick={() => onSelectBank(bank)}>
            <CardHeader>
              <CardTitle className="flex items-center">
                <FileText className="h-5 w-5 mr-2 text-blue-600" />
                {bank.name}
              </CardTitle>
              <CardDescription>{bank.description}</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="flex justify-between text-sm text-gray-500">
                <span>{bank.question_count} 道题目</span>
                <span>{new Date(bank.created_at).toLocaleDateString()}</span>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}

// 文档上传组件
function DocumentUpload({ bankId, onUploadSuccess }) {
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [parsedQuestions, setParsedQuestions] = useState(null)

  const handleFileChange = (e) => {
    setFile(e.target.files[0])
  }

  const handleUpload = async () => {
    if (!file) return

    setLoading(true)
    try {
      const result = await apiClient.uploadDocument(bankId, file)
      setParsedQuestions(result.questions)
    } catch (error) {
      alert('文档上传失败：' + error.message)
    } finally {
      setLoading(false)
    }
  }

  const handleConfirm = async () => {
    if (!parsedQuestions) return

    setLoading(true)
    try {
      await apiClient.confirmUpload(bankId, parsedQuestions)
      onUploadSuccess()
      setParsedQuestions(null)
      setFile(null)
    } catch (error) {
      alert('保存题目失败：' + error.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-4">
      <div className="space-y-2">
        <Label htmlFor="document-file">选择文档文件</Label>
        <Input
          id="document-file"
          type="file"
          accept=".txt,.md,.pdf,.docx,.doc"
          onChange={handleFileChange}
        />
        <p className="text-sm text-gray-500">
          支持格式：TXT、Markdown、PDF、Word文档
        </p>
      </div>
      
      {file && !parsedQuestions && (
        <Button onClick={handleUpload} disabled={loading}>
          {loading ? '解析中...' : '上传并解析'}
        </Button>
      )}

      {parsedQuestions && (
        <div className="space-y-4">
          <h3 className="text-lg font-semibold">解析结果预览</h3>
          <p className="text-sm text-gray-600">
            共解析出 {parsedQuestions.length} 道题目，请检查并确认：
          </p>
          <div className="max-h-60 overflow-y-auto space-y-2">
            {parsedQuestions.slice(0, 3).map((question, index) => (
              <Card key={index} className="p-3">
                <p className="font-medium">{question.content}</p>
                {question.options && (
                  <div className="mt-2 text-sm text-gray-600">
                    {question.options.map((option, i) => (
                      <div key={i}>{option}</div>
                    ))}
                  </div>
                )}
                <p className="mt-1 text-sm text-green-600">答案：{question.answer}</p>
              </Card>
            ))}
            {parsedQuestions.length > 3 && (
              <p className="text-sm text-gray-500">...还有 {parsedQuestions.length - 3} 道题目</p>
            )}
          </div>
          <div className="flex space-x-2">
            <Button onClick={handleConfirm} disabled={loading}>
              {loading ? '保存中...' : '确认保存'}
            </Button>
            <Button variant="outline" onClick={() => setParsedQuestions(null)}>
              重新上传
            </Button>
          </div>
        </div>
      )}
    </div>
  )
}

// 题库详情组件
function QuestionBankDetail({ bank, onBack, onStartPractice, onRefresh }) {
  const [showUpload, setShowUpload] = useState(false)
  const [questions, setQuestions] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadQuestions()
  }, [bank.id])

  const loadQuestions = async () => {
    try {
      const result = await apiClient.getQuestions(bank.id)
      setQuestions(result)
    } catch (error) {
      console.error('加载题目失败：', error)
    } finally {
      setLoading(false)
    }
  }

  const handleUploadSuccess = () => {
    setShowUpload(false)
    loadQuestions()
    onRefresh()
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <Button variant="outline" onClick={onBack} className="mb-4">
            ← 返回题库列表
          </Button>
          <h2 className="text-2xl font-bold text-gray-900">{bank.name}</h2>
          <p className="text-gray-600">{bank.description}</p>
        </div>
        <div className="space-x-2">
          <Button variant="outline" onClick={() => setShowUpload(!showUpload)}>
            <Upload className="h-4 w-4 mr-2" />
            导入文档
          </Button>
          <Button onClick={onStartPractice} disabled={questions.length === 0}>
            <Brain className="h-4 w-4 mr-2" />
            开始刷题
          </Button>
        </div>
      </div>
      
      {showUpload && (
        <Card>
          <CardHeader>
            <CardTitle>导入文档</CardTitle>
          </CardHeader>
          <CardContent>
            <DocumentUpload bankId={bank.id} onUploadSuccess={handleUploadSuccess} />
          </CardContent>
        </Card>
      )}
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Card>
          <CardHeader>
            <CardTitle className="text-lg">题目统计</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-3xl font-bold text-blue-600">{questions.length}</div>
            <p className="text-gray-500">总题目数</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader>
            <CardTitle className="text-lg">题目类型</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-1 text-sm">
              {Object.entries(
                questions.reduce((acc, q) => {
                  acc[q.type] = (acc[q.type] || 0) + 1
                  return acc
                }, {})
              ).map(([type, count]) => (
                <div key={type} className="flex justify-between">
                  <span>{type}</span>
                  <span>{count}</span>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
        <Card>
          <CardHeader>
            <CardTitle className="text-lg">最近更新</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-sm text-gray-600">
              {new Date(bank.created_at).toLocaleString()}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}

// 刷题组件
function PracticePage({ bank, onBack, onFinish }) {
  const [questions, setQuestions] = useState([])
  const [currentQuestion, setCurrentQuestion] = useState(0)
  const [selectedAnswer, setSelectedAnswer] = useState('')
  const [showResult, setShowResult] = useState(false)
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(true)
  
  useEffect(() => {
    loadPracticeQuestions()
  }, [bank.id])

  const loadPracticeQuestions = async () => {
    try {
      const result = await apiClient.getPracticeQuestions(bank.id, 10)
      setQuestions(result)
    } catch (error) {
      alert('加载题目失败：' + error.message)
    } finally {
      setLoading(false)
    }
  }
  
  if (loading) {
    return <div className="text-center py-8">加载题目中...</div>
  }

  if (questions.length === 0) {
    return (
      <div className="text-center py-8">
        <p className="text-gray-600 mb-4">该题库中没有题目</p>
        <Button onClick={onBack}>返回题库</Button>
      </div>
    )
  }
  
  const question = questions[currentQuestion]
  
  const handleSubmit = async () => {
    if (!selectedAnswer) return

    try {
      const result = await apiClient.submitAnswer(question.id, selectedAnswer)
      setResult(result)
      setShowResult(true)
    } catch (error) {
      alert('提交答案失败：' + error.message)
    }
  }
  
  const handleNext = () => {
    if (currentQuestion < questions.length - 1) {
      setCurrentQuestion(currentQuestion + 1)
      setSelectedAnswer('')
      setShowResult(false)
      setResult(null)
    } else {
      onFinish()
    }
  }
  
  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <Button variant="outline" onClick={onBack}>
          ← 返回题库
        </Button>
        <div className="text-sm text-gray-500">
          题目 {currentQuestion + 1} / {questions.length}
        </div>
      </div>
      
      <Card>
        <CardHeader>
          <CardTitle className="text-xl">{question.content}</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          {question.options && (
            <div className="space-y-2">
              {question.options.map((option, index) => (
                <div key={index} className="flex items-center space-x-2">
                  <input
                    type="radio"
                    id={`option-${index}`}
                    name="answer"
                    value={option.charAt(0)}
                    checked={selectedAnswer === option.charAt(0)}
                    onChange={(e) => setSelectedAnswer(e.target.value)}
                    className="w-4 h-4 text-blue-600"
                  />
                  <label htmlFor={`option-${index}`} className="text-gray-700 cursor-pointer">
                    {option}
                  </label>
                </div>
              ))}
            </div>
          )}

          {!question.options && (
            <div className="space-y-2">
              <Label htmlFor="answer-input">请输入答案：</Label>
              <Input
                id="answer-input"
                value={selectedAnswer}
                onChange={(e) => setSelectedAnswer(e.target.value)}
                placeholder="请输入您的答案"
              />
            </div>
          )}
          
          {showResult && result && (
            <div className={`p-4 rounded-lg ${result.is_correct ? 'bg-green-50 border border-green-200' : 'bg-red-50 border border-red-200'}`}>
              <div className="flex items-center mb-2">
                <CheckCircle className={`h-5 w-5 mr-2 ${result.is_correct ? 'text-green-600' : 'text-red-600'}`} />
                <span className={`font-semibold ${result.is_correct ? 'text-green-800' : 'text-red-800'}`}>
                  {result.is_correct ? '回答正确！' : '回答错误！'}
                </span>
              </div>
              <p className="text-gray-700">正确答案：{result.correct_answer}</p>
              {result.explanation && (
                <p className="text-gray-600 mt-2">{result.explanation}</p>
              )}
            </div>
          )}
          
          <div className="flex justify-end space-x-2">
            {!showResult ? (
              <Button onClick={handleSubmit} disabled={!selectedAnswer}>
                提交答案
              </Button>
            ) : (
              <Button onClick={handleNext}>
                {currentQuestion < questions.length - 1 ? '下一题' : '完成练习'}
              </Button>
            )}
          </div>
        </CardContent>
      </Card>
    </div>
  )
}

// 主应用组件
function App() {
  const [user, setUser] = useState(null)
  const [currentView, setCurrentView] = useState('banks')
  const [selectedBank, setSelectedBank] = useState(null)
  const [questionBanks, setQuestionBanks] = useState([])
  const [loading, setLoading] = useState(true)
  
  useEffect(() => {
    checkAuth()
  }, [])

  const checkAuth = async () => {
    try {
      const userData = await apiClient.getCurrentUser()
      setUser(userData.username)
      loadQuestionBanks()
    } catch (error) {
      // 用户未登录
    } finally {
      setLoading(false)
    }
  }

  const loadQuestionBanks = async () => {
    try {
      const banks = await apiClient.getQuestionBanks()
      setQuestionBanks(banks)
    } catch (error) {
      console.error('加载题库失败：', error)
    }
  }
  
  const handleLogin = (username) => {
    setUser(username)
    loadQuestionBanks()
  }
  
  const handleLogout = async () => {
    try {
      await apiClient.logout()
    } catch (error) {
      console.error('退出失败：', error)
    }
    setUser(null)
    setCurrentView('banks')
    setSelectedBank(null)
    setQuestionBanks([])
  }
  
  const handleSelectBank = (bank) => {
    setSelectedBank(bank)
    setCurrentView('bankDetail')
  }
  
  const handleStartPractice = () => {
    setCurrentView('practice')
  }
  
  const handleFinishPractice = () => {
    setCurrentView('bankDetail')
    alert('练习完成！')
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-blue-600"></div>
          <p className="mt-4 text-gray-600">加载中...</p>
        </div>
      </div>
    )
  }
  
  if (!user) {
    return <AuthPage onLogin={handleLogin} />
  }
  
  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar user={user} onLogout={handleLogout} />
      <main className="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
        {currentView === 'banks' && (
          <QuestionBankList
            questionBanks={questionBanks}
            onSelectBank={handleSelectBank}
            onRefresh={loadQuestionBanks}
          />
        )}
        {currentView === 'bankDetail' && selectedBank && (
          <QuestionBankDetail
            bank={selectedBank}
            onBack={() => setCurrentView('banks')}
            onStartPractice={handleStartPractice}
            onRefresh={loadQuestionBanks}
          />
        )}
        {currentView === 'practice' && selectedBank && (
          <PracticePage
            bank={selectedBank}
            onBack={() => setCurrentView('bankDetail')}
            onFinish={handleFinishPractice}
          />
        )}
      </main>
    </div>
  )
}

export default App

