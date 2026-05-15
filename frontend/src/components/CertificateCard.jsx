export default function CertificateCard({ certificate }) {
  return (
    <div className="bg-white p-4 rounded-lg shadow">
      <h3 className="font-bold text-lg">{certificate.title}</h3>
      <p className="text-gray-600">Recipient: {certificate.recipient_name}</p>
      <p className="text-gray-500 text-sm">
        Issued: {new Date(certificate.issued_at).toLocaleDateString()}
      </p>
      <div className="mt-3 flex space-x-2">
        <button className="text-blue-600 hover:underline text-sm">
          Download
        </button>
        <button className="text-gray-600 hover:underline text-sm">
          View
        </button>
      </div>
    </div>
  )
}