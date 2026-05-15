import { useParams } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { api } from '../services/api.js'

export default function VerifyPublic() {
  const { certId } = useParams()
  
  const { data, isLoading, error } = useQuery({
    queryKey: ['verify', certId],
    queryFn: () => api.verifyCertificate(certId)
  })

  if (isLoading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <p>Verifying certificate...</p>
      </div>
    )
  }

  if (error || !data?.valid) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="bg-red-100 p-6 rounded-lg">
          <h2 className="text-xl font-bold text-red-700">Invalid Certificate</h2>
          <p className="text-red-600">This certificate could not be verified.</p>
        </div>
      </div>
    )
  }

  return (
    <div className="flex items-center justify-center min-h-screen">
      <div className="bg-green-100 p-6 rounded-lg">
        <h2 className="text-xl font-bold text-green-700">Valid Certificate</h2>
        <p><strong>Recipient:</strong> {data.certificate.recipient_name}</p>
        <p><strong>Title:</strong> {data.certificate.title}</p>
        <p><strong>Issued:</strong> {new Date(data.certificate.issued_at).toLocaleDateString()}</p>
      </div>
    </div>
  )
}