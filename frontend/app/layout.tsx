import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'Resume2Portfolio - Transform Your Resume into a Portfolio',
  description: 'Upload your resume and generate a professional portfolio website',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
