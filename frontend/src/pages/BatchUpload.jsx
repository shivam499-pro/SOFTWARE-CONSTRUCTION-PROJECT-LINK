import { useState, useEffect } from 'react'
import { useDropzone } from 'react-dropzone'
import { useMutation, useQueryClient } from '@tanstack/react-query'
import { api } from '../services/api.js'
import BatchProgressBar from '../components/BatchProgressBar.jsx'

export default function BatchUpload() {
  const [file, setFile] = useState(null)
  const [jobId, setJobId] = useState(null)
  const queryClient = useQueryClient()

  const mutation = useMutation({
    mutationFn: (file) => api.uploadBatch(file),
    onSuccess: (data) => {
      setJobId(data.job_id)
    }
  })

  const { getRootProps, getInputProps } = useDropzone({
    accept: {
      'text/csv': ['.csv'],
      'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': ['.xlsx'],
      'application/vnd.ms-excel': ['.xls']
    },
    onDrop: (acceptedFiles) => {
      setFile(acceptedFiles[0])
    }
  })

  const handleUpload = () => {
    if (file) {
      mutation.mutate(file)
    }
  }

  return (
    <div className="container mx-auto p-4 max-w-2xl">
      <h1 className="text-3xl font-bold mb-6">Batch Upload</h1>
      
      <div className="bg-white p-6 rounded-lg shadow">
        <div {...getRootProps()} className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center cursor-pointer hover:border-blue-500">
          <input {...getInputProps()} />
          <p className="text-gray-600">
            {file ? file.name : 'Drag & drop a CSV or Excel file here, or click to select'}
          </p>
        </div>
        
        {file && (
          <button
            onClick={handleUpload}
            disabled={mutation.isPending}
            className="mt-4 w-full bg-blue-600 text-white py-2 rounded hover:bg-blue-700 disabled:opacity-50"
          >
            {mutation.isPending ? 'Uploading...' : 'Start Batch Processing'}
          </button>
        )}
        
        {jobId && <BatchProgressBar jobId={jobId} />}
      </div>
    </div>
  )
}