// [Task]: T015 (App Layout)
// [Spec]: specs/001-phase-ii-web-app/spec.md
// [Phase]: Hackathon II Phase II

import './globals.css';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Phase II Todo App',
  description: 'Full-stack todo application with JWT authentication',
};

export default function RootLayout({
  children,
}: {
  children: React.Node;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
