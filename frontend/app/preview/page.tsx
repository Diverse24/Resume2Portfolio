'use client'

import { useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'
import PortfolioRenderer from '@/components/PortfolioRenderer'
import axios from 'axios'

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export default function PreviewPage() {
  const [resumeData, setResumeData] = useState<any>(null)
  const [selectedTemplate, setSelectedTemplate] = useState<string>('')
  const [portfolioHtml, setPortfolioHtml] = useState<string>('')
  const [templates, setTemplates] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [generating, setGenerating] = useState(false)
  const router = useRouter()

  useEffect(() => {
    // Load data from sessionStorage
    const storedData = sessionStorage.getItem('resumeData')
    const storedTemplate = sessionStorage.getItem('selectedTemplate')

    if (!storedData || !storedTemplate) {
      router.push('/upload')
      return
    }

    setResumeData(JSON.parse(storedData))
    setSelectedTemplate(storedTemplate)

    // Fetch templates
    axios
      .get(`${API_BASE_URL}/api/portfolio/templates`)
      .then((response) => {
        setTemplates(response.data.templates)
        setLoading(false)
        // Generate initial portfolio
        generatePortfolio(storedTemplate, JSON.parse(storedData))
      })
      .catch((error) => {
        console.error('Error fetching templates:', error)
        setLoading(false)
      })
  }, [router])

  const generatePortfolio = async (template: string, data: any) => {
    setGenerating(true)
    try {
      const response = await axios.post(`${API_BASE_URL}/api/portfolio/generate`, {
        template,
        resume_data: data,
      })

      if (response.data.success && response.data.html) {
        setPortfolioHtml(response.data.html)
      }
    } catch (error: any) {
      console.error('Error generating portfolio:', error)
      alert('Failed to generate portfolio. Please try again.')
    } finally {
      setGenerating(false)
    }
  }

  const handleTemplateChange = (templateId: string) => {
    setSelectedTemplate(templateId)
    if (resumeData) {
      generatePortfolio(templateId, resumeData)
    }
  }

  const handleExport = async () => {
    if (!resumeData || !selectedTemplate) return

    try {
      const response = await axios.post(
        `${API_BASE_URL}/api/portfolio/export`,
        {
          template: selectedTemplate,
          resume_data: resumeData,
        },
        {
          responseType: 'blob',
        }
      )

      // Create download link
      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', `portfolio_${selectedTemplate}.html`)
      document.body.appendChild(link)
      link.click()
      link.remove()
      window.URL.revokeObjectURL(url)
    } catch (error: any) {
      console.error('Error exporting portfolio:', error)
      alert('Failed to export portfolio. Please try again.')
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
    <main className="min-h-screen bg-gradient-to-br from-primary-50 to-primary-100 py-8 px-4">
      <div className="max-w-7xl mx-auto">
        <div className="bg-white rounded-lg shadow-lg p-6 mb-6">
          <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
            <div>
              <h1 className="text-3xl font-bold text-gray-800 mb-2">Portfolio Preview</h1>
              <p className="text-gray-600">
                Review your portfolio and switch templates if needed
              </p>
            </div>
            <div className="flex gap-4">
              <select
                value={selectedTemplate}
                onChange={(e) => handleTemplateChange(e.target.value)}
                className="border border-gray-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-primary-500"
                disabled={generating}
              >
                {templates.map((template) => (
                  <option key={template.id} value={template.id}>
                    {template.name}
                  </option>
                ))}
              </select>
              <button
                onClick={handleExport}
                disabled={generating || !portfolioHtml}
                className="bg-primary-500 text-white px-6 py-2 rounded-lg font-semibold hover:bg-primary-600 transition-colors disabled:bg-gray-300 disabled:cursor-not-allowed"
              >
                Export Portfolio
              </button>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow-lg p-6">
          {generating ? (
            <div className="flex flex-col items-center justify-center py-12">
              <div className="animate-spin rounded-full h-16 w-16 border-b-2 border-primary-500 mb-4"></div>
              <p className="text-gray-600">Generating portfolio...</p>
            </div>
          ) : (
            <div className="w-full" style={{ minHeight: '800px' }}>
              <PortfolioRenderer html={portfolioHtml} template={selectedTemplate} />
            </div>
          )}
        </div>
      </div>
    </main>
  )
}
