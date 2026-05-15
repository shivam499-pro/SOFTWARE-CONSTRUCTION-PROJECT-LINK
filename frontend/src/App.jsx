import { Routes, Route, Navigate } from 'react-router-dom'
import { AuthProvider, useAuth } from './hooks/useAuth.js'
import Login from './pages/Login.jsx'
import Dashboard from './pages/Dashboard.jsx'
import IssueCertificate from './pages/IssueCertificate.jsx'
import BatchUpload from './pages/BatchUpload.jsx'
import Templates from './pages/Templates.jsx'
import VerifyPublic from './pages/VerifyPublic.jsx'
import ProtectedRoute from './components/ProtectedRoute.jsx'

function AppContent() {
  const { user, loading } = useAuth()

  if (loading) {
    return <div className="flex items-center justify-center min-h-screen">Loading...</div>
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Routes>
        <Route path="/login" element={!user ? <Login /> : <Navigate to="/dashboard" />} />
        <Route path="/verify/:certId" element={<VerifyPublic />} />
        
        <Route element={<ProtectedRoute />}>
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/issue" element={<IssueCertificate />} />
          <Route path="/batch" element={<BatchUpload />} />
          <Route path="/templates" element={<Templates />} />
        </Route>
        
        <Route path="/" element={<Navigate to={user ? "/dashboard" : "/login"} />} />
      </Routes>
    </div>
  )
}

function App() {
  return (
    <AuthProvider>
      <AppContent />
    </AuthProvider>
  )
}

export default App