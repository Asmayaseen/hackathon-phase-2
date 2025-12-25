// [Task]: T015
// [Spec]: specs/001-phase-ii-web-app/spec.md
// [Phase]: Hackathon II Phase II

/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  env: {
    NEXT_PUBLIC_API_URL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',
  },
}

module.exports = nextConfig
