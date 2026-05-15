import { useQuery } from '@tanstack/react-query'
import { api } from '../services/api.js'

export default function Templates() {
  const { data: templates, isLoading } = useQuery({
    queryKey: ['templates'],
    queryFn: () => api.getTemplates()
  })

  if (isLoading) {
    return <div className="flex items-center justify-center min-h-screen">Loading...</div>
  }

  return (
    <div className="container mx-auto p-4">
      <h1 className="text-3xl font-bold mb-6">Certificate Templates</h1>
      
      {templates && templates.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {templates.map(template => (
            <div key={template.id} className="bg-white p-4 rounded-lg shadow">
              <h3 className="font-bold">{template.name}</h3>
              <p className="text-gray-600 text-sm">{template.description}</p>
            </div>
          ))}
        </div>
      ) : (
        <p className="text-gray-500">No templates found. Upload your first template!</p>
      )}
    </div>
  )
}