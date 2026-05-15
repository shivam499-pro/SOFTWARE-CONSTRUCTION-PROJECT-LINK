import axios from 'axios'

const api = axios.create({
  baseURL: '/api'
})

let token = null

export const setToken = (newToken) => {
  token = newToken
  if (newToken) {
    api.defaults.headers.common['Authorization'] = `Bearer ${newToken}`
  } else {
    delete api.defaults.headers.common['Authorization']
  }
}

export const login = (email, password) => api.post('/auth/login', { email, password })
export const register = (email, password) => api.post('/auth/register', { email, password })
export const getCurrentUser = () => api.get('/auth/me')

export const getCertificates = () => api.get('/certs')
export const issueCertificate = (data) => api.post('/certs', data)
export const getCertificate = (id) => api.get(`/certs/${id}`)
export const downloadCertificate = (id) => api.get(`/certs/${id}/download`)
export const deleteCertificate = (id) => api.delete(`/certs/${id}`)

export const uploadBatch = (file) => {
  const formData = new FormData()
  formData.append('file', file)
  return api.post('/batch/upload', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
}
export const getBatchStatus = (jobId) => api.get(`/batch/${jobId}`)
export const getBatchJobs = () => api.get('/batch')

export const getTemplates = () => api.get('/templates')
export const createTemplate = (data) => api.post('/templates', data)
export const deleteTemplate = (id) => api.delete(`/templates/${id}`)

export const verifyCertificate = (certId) => api.get(`/verify/${certId}`)

export { api }