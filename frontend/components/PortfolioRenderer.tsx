'use client'

import { useEffect, useRef } from 'react'

interface PortfolioRendererProps {
  html: string
  template: string
}

export default function PortfolioRenderer({ html, template }: PortfolioRendererProps) {
  const iframeRef = useRef<HTMLIFrameElement>(null)

  useEffect(() => {
    if (iframeRef.current && html) {
      const iframe = iframeRef.current
      const iframeDoc = iframe.contentDocument || iframe.contentWindow?.document

      if (iframeDoc) {
        iframeDoc.open()
        iframeDoc.write(html)
        iframeDoc.close()
      }
    }
  }, [html])

  if (!html) {
    return (
      <div className="w-full h-full flex items-center justify-center bg-gray-100 rounded-lg">
        <p className="text-gray-500">No portfolio preview available</p>
      </div>
    )
  }

  return (
    <div className="w-full h-full border border-gray-300 rounded-lg overflow-hidden bg-white shadow-lg">
      <div className="bg-gray-100 px-4 py-2 border-b border-gray-300 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="w-3 h-3 rounded-full bg-red-500"></div>
          <div className="w-3 h-3 rounded-full bg-yellow-500"></div>
          <div className="w-3 h-3 rounded-full bg-green-500"></div>
        </div>
        <span className="text-xs text-gray-600 font-medium">
          {template} Template Preview
        </span>
      </div>
      <iframe
        ref={iframeRef}
        className="w-full h-full border-0"
        style={{ minHeight: '600px' }}
        title="Portfolio Preview"
      />
    </div>
  )
}
