import { useQuery } from '@tanstack/react-query'
import { Link } from 'react-router-dom'
import { api } from '../services/api.js'
import CertificateCard from '../components/CertificateCard.jsx'

export default function Dashboard() {
  const { data: certificates, isLoading } = useQuery({
    queryKey: ['certificates'],
    queryFn: () => api.getCertificates()
  })

  if (isLoading) {
    return <div className="flex items-center justify-center min-h-screen">Loading...</div>
  }

  return (
    <div className="container mx-auto p-4">
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-3xl font-bold">My Certificates</h1>
        <div className="space-x-2">
          <Link to="/issue" className="bg-blue-600 text-white px-4 py-2 rounded">
            Issue Certificate
          </Link>
          <Link to="/batch" className="bg-green-600 text-white px-4 py-2 rounded">
            Batch Upload
          </Link>
        </div>
      </div>

      {certificates && certificates.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {certificates.map(cert => (
            <CertificateCard key={cert.id} certificate={cert} />
          ))}
        </div>
      ) : (
        <p className="text-gray-500">No certificates found. Issue your first certificate!</p>
      )}
    </div>
  )
}