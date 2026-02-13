import ErrorBoundary from '../common/ErrorBoundary/ErrorBoundary'
import { NavLink } from 'react-router-dom'
import type { ReactNode } from 'react'
import './Layout.css'

interface LayoutProps {
  children?: ReactNode
}

export default function Layout({ children }: LayoutProps) {
  return (
    <div className="layout">
      <header className="header">
        <div className="logo">InCard</div>
        <nav className="nav">
          <NavLink to="/" className="nav-link">Home</NavLink>
          <NavLink to="/cards" className="nav-link">Cards</NavLink>
          <NavLink to="/tags" className="nav-link">Tags</NavLink>
        </nav>
      </header>
      <main className="main">
        <ErrorBoundary>
          {children}
        </ErrorBoundary>
      </main>
      <footer className="footer">
        Everything in Card &copy; 2026
      </footer>
    </div>
  )
}
