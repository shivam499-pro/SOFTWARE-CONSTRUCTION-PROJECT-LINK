import { useState, useEffect } from 'react'
import { useQuery } from '@tanstack/react-query'
import { api } from '../services/api.js'

export default function BatchProgressBar({ jobId }) {
  const { data, isLoading } = useQuery({
    queryKey: ['batch', jobId],
    queryFn: () => api.getBatchStatus(jobId),
    refetchInterval: 2000
  })

  if (isLoading) return <p>Loading batch status...</p>

  const progress = data?.progress || 0
  const status = data?.status || 'pending'

  return (
    <div className="mt-4">
      <div className="flex justify-between mb-2">
        <span className="text-sm font-medium">Progress</span>
        <span className="text-sm">{progress}%</span>
      </div>
      <div className="w-full bg-gray-200 rounded-full h-2.5">
        <div 
          className="bg-blue-600 h-2.5 rounded-full transition-all duration-300"
          style={{ width: `${progress}%` }}
        />
      </div>
      <p className="text-sm text-gray-600 mt-2">Status: {status}</p>
    </div>
  )
}