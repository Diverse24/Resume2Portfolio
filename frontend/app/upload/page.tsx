'use client'

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import ResumeUploader from '@/components/ResumeUploader'
import axios from 'axios'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export default function UploadPage() {
  const [error, setError] = useState<string>('')
  const [isParsing, setIsParsing] = useState(false)
  const router = useRouter()

  const handleUploadSuccess = async (filename: string, filePath: string) => {
    setIsParsing(true)
    setError('')

    try {
      // Parse the uploaded file
      const parseResponse = await axios.post(`${API_BASE_URL}/api/parser/parse`, {
        file_path: filePath,
        use_ai: true,
      })

      if (parseResponse.data.success && parseResponse.data.data) {
        // Store the parsed data in sessionStorage
        sessionStorage.setItem('resumeData', JSON.stringify(parseResponse.data.data))
        sessionStorage.setItem('uploadedFile', filename)
        
        // Navigate to templates page
        router.push('/templates')
      } else {
        setError('Failed to parse resume. Please try again.')
      }
    } catch (error: any) {
      console.error('Parse error:', error)
      setError(error.response?.data?.detail || 'Failed to parse resume. Please try again.')
    } finally {
      setIsParsing(false)
    }
  }

  const handleError = (errorMessage: string) => {
    setError(errorMessage)
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-primary-50 to-primary-100 py-12 px-4">
      <div className="max-w-4xl mx-auto">
        <div className="bg-white rounded-lg shadow-lg p-8">
          <h1 className="text-3xl font-bold text-gray-800 mb-2">Upload Your Resume</h1>
          <p className="text-gray-600 mb-8">
            Upload your resume (PDF, DOCX, or TXT) and we'll extract the information to create your portfolio.
          </p>

          {error && (
            <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg">
              <p className="text-red-800">{error}</p>
            </div>
          )}

          {isParsing ? (
            <div className="flex flex-col items-center justify-center py-12">
              <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-primary-500 mb-4"></div>
              <p className="text-gray-600 text-lg">Parsing your resume...</p>
              <p className="text-gray-500 text-sm mt-2">This may take a few moments</p>
            </div>
          ) : (
            <ResumeUploader onUploadSuccess={handleUploadSuccess} onError={handleError} />
          )}
        </div>
      </div>
    </main>
  )
}
