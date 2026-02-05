'use client'

import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import axios from 'axios'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

interface Template {
  id: string
  name: string
  description: string
}

export default function TemplatesPage() {
  const [templates, setTemplates] = useState<Template[]>([])
  const [selectedTemplate, setSelectedTemplate] = useState<string>('')
  const [resumeData, setResumeData] = useState<any>(null)
  const [loading, setLoading] = useState(true)
  const router = useRouter()

  useEffect(() => {
    // Load resume data from sessionStorage
    const storedData = sessionStorage.getItem('resumeData')
    if (!storedData) {
      router.push('/upload')
      return
    }

    setResumeData(JSON.parse(storedData))

    // Fetch available templates
    axios
      .get(`${API_BASE_URL}/api/portfolio/templates`)
      .then((response) => {
        setTemplates(response.data.templates)
        if (response.data.templates.length > 0) {
          setSelectedTemplate(response.data.templates[0].id)
        }
        setLoading(false)
      })
      .catch((error) => {
        console.error('Error fetching templates:', error)
        setLoading(false)
      })
  }, [router])

  const handleContinue = () => {
    if (selectedTemplate && resumeData) {
      sessionStorage.setItem('selectedTemplate', selectedTemplate)
      router.push('/preview')
    }
  }

  if (loading) {
    return (
      <main className="min-h-screen bg-gradient-to-br from-primary-50 to-primary-100 flex items-center justify-center">
        <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-primary-500"></div>
      </main>
    )
  }

  return (
    <main className="min-h-screen bg-gradient-to-br from-primary-50 to-primary-100 py-12 px-4">
      <div className="max-w-6xl mx-auto">
        <div className="bg-white rounded-lg shadow-lg p-8">
          <h1 className="text-3xl font-bold text-gray-800 mb-2">Choose a Template</h1>
          <p className="text-gray-600 mb-8">
            Select a template that best fits your style and profession.
          </p>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-8">
            {templates.map((template) => (
              <div
                key={template.id}
                className={`border-2 rounded-lg p-6 cursor-pointer transition-all ${
                  selectedTemplate === template.id
                    ? 'border-primary-500 bg-primary-50 shadow-md'
                    : 'border-gray-200 hover:border-primary-300'
                }`}
                onClick={() => setSelectedTemplate(template.id)}
              >
                <h3 className="text-xl font-semibold text-gray-800 mb-2">
                  {template.name}
                </h3>
                <p className="text-gray-600">{template.description}</p>
                {selectedTemplate === template.id && (
                  <div className="mt-4 flex items-center text-primary-600">
                    <svg
                      className="w-5 h-5 mr-2"
                      fill="currentColor"
                      viewBox="0 0 20 20"
                    >
                      <path
                        fillRule="evenodd"
                        d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z"
                        clipRule="evenodd"
                      />
                    </svg>
                    <span className="font-medium">Selected</span>
                  </div>
                )}
              </div>
            ))}
          </div>

          <div className="flex justify-end">
            <button
              onClick={handleContinue}
              disabled={!selectedTemplate}
              className="bg-primary-500 text-white px-8 py-3 rounded-lg font-semibold hover:bg-primary-600 transition-colors disabled:bg-gray-300 disabled:cursor-not-allowed"
            >
              Continue to Preview
            </button>
          </div>
        </div>
      </div>
    </main>
  )
}
