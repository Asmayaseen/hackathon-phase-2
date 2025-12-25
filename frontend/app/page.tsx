// [Task]: T066, T067, T068, T069, T070
// [Spec]: specs/001-phase-ii-web-app/spec.md
// [Phase]: Hackathon II Phase II

export default function LandingPage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-indigo-50 to-purple-50">
      {/* Hero Section (T066) */}
      <div className="max-w-6xl mx-auto px-4 py-20">
        <div className="text-center">
          <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6">
            Phase II Todo App
          </h1>
          <p className="text-xl md:text-2xl text-gray-700 mb-8">
            Full-stack task management with secure authentication and modern UI
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <a
              href="/signup"
              className="bg-blue-600 text-white px-8 py-3 rounded-lg hover:bg-blue-700 font-medium text-lg transition-colors"
            >
              Get Started
            </a>
            <a
              href="/login"
              className="bg-white text-blue-600 px-8 py-3 rounded-lg hover:bg-gray-50 font-medium text-lg border-2 border-blue-600 transition-colors"
            >
              Log In
            </a>
          </div>
        </div>
      </div>

      {/* Features Section (T067) */}
      <div className="max-w-6xl mx-auto px-4 py-16">
        <h2 className="text-3xl font-bold text-center mb-12 text-gray-900">
          Core Features
        </h2>
        <div className="grid md:grid-cols-3 gap-8">
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">🔐</div>
            <h3 className="text-xl font-semibold mb-2">User Authentication</h3>
            <p className="text-gray-600">Secure JWT-based authentication with email and password</p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">✅</div>
            <h3 className="text-xl font-semibold mb-2">Task CRUD</h3>
            <p className="text-gray-600">Create, read, update, delete, and mark tasks as complete</p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">👤</div>
            <h3 className="text-xl font-semibold mb-2">User Isolation</h3>
            <p className="text-gray-600">Each user sees only their own tasks - complete data privacy</p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">🎨</div>
            <h3 className="text-xl font-semibold mb-2">Modern UI</h3>
            <p className="text-gray-600">Beautiful, responsive design with Tailwind CSS</p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">💾</div>
            <h3 className="text-xl font-semibold mb-2">Data Persistence</h3>
            <p className="text-gray-600">Cloud-hosted Neon PostgreSQL database</p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">🤖</div>
            <h3 className="text-xl font-semibold mb-2">AI Agent Integration</h3>
            <p className="text-gray-600">MCP server and reusable subagents for agent workflows</p>
          </div>
        </div>
      </div>

      {/* Tech Stack Section (T068) */}
      <div className="max-w-6xl mx-auto px-4 py-16">
        <h2 className="text-3xl font-bold text-center mb-12 text-gray-900">
          Technology Stack
        </h2>
        <div className="grid md:grid-cols-3 gap-8 text-center">
          <div className="bg-white p-8 rounded-lg shadow-lg">
            <h3 className="text-2xl font-bold mb-2 text-gray-900">Next.js 16</h3>
            <p className="text-gray-600">App Router, TypeScript, Tailwind CSS</p>
          </div>
          <div className="bg-white p-8 rounded-lg shadow-lg">
            <h3 className="text-2xl font-bold mb-2 text-gray-900">FastAPI</h3>
            <p className="text-gray-600">Python, SQLModel, Async PostgreSQL</p>
          </div>
          <div className="bg-white p-8 rounded-lg shadow-lg">
            <h3 className="text-2xl font-bold mb-2 text-gray-900">Neon DB</h3>
            <p className="text-gray-600">Serverless PostgreSQL Database</p>
          </div>
        </div>
      </div>

      {/* CTA Section (T069) */}
      <div className="max-w-4xl mx-auto px-4 py-16 text-center">
        <div className="bg-blue-600 text-white rounded-2xl p-12 shadow-2xl">
          <h2 className="text-3xl font-bold mb-4">Ready to Get Organized?</h2>
          <p className="text-xl mb-8">Start managing your tasks today with our secure, modern platform</p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <a
              href="/signup"
              className="bg-white text-blue-600 px-8 py-3 rounded-lg hover:bg-gray-100 font-medium text-lg transition-colors"
            >
              Sign Up Free
            </a>
            <a
              href="/login"
              className="bg-blue-700 text-white px-8 py-3 rounded-lg hover:bg-blue-800 font-medium text-lg transition-colors"
            >
              View Demo
            </a>
          </div>
        </div>
      </div>

      {/* Footer */}
      <div className="max-w-6xl mx-auto px-4 py-8 text-center text-gray-600">
        <p>Phase II Full-Stack Todo App - Hackathon Submission</p>
        <p className="mt-2">Built with ❤️ using Next.js, FastAPI, and Neon PostgreSQL</p>
      </div>
    </div>
  );
}
