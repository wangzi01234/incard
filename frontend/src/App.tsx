import { Routes, Route } from 'react-router-dom'
import Layout from './components/layout/Layout'
import HomePage from './pages/HomePage/HomePage'
import CardDetailPage from './pages/CardDetailPage/CardDetailPage'
import CardsPage from './pages/CardsPage/CardsPage'
import TagsPage from './pages/TagsPage/TagsPage'

function App() {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/cards" element={<CardsPage />} />
        <Route path="/cards/:id" element={<CardDetailPage />} />
        <Route path="/tags" element={<TagsPage />} />
      </Routes>
    </Layout>
  )
}

export default App
