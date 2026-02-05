import Link from 'next/link'

export default function Home() {
  return (
    <main className="min-h-screen flex flex-col items-center justify-center bg-gradient-to-br from-primary-500 to-primary-700 p-8">
      <div className="max-w-4xl w-full text-center">
        <h1 className="text-5xl font-bold text-white mb-4">
          Resume2Portfolio
        </h1>
        <p className="text-xl text-white/90 mb-8">
          Transform your resume into a stunning portfolio website in minutes
        </p>
        <Link
          href="/upload"
          className="inline-block bg-white text-primary-600 px-8 py-3 rounded-lg font-semibold text-lg hover:bg-gray-100 transition-colors shadow-lg"
        >
          Get Started
        </Link>
      </div>
    </main>
  )
}
