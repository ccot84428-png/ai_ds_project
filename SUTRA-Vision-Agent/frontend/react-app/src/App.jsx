import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import './App.css'

// Pages
import Dashboard from './pages/Dashboard'
import CodingStudio from './pages/CodingStudio'
import TradingRoom from './pages/TradingRoom'
import Learning from './pages/Learning'
import LinkGenerator from './pages/LinkGenerator'

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/coding" element={<CodingStudio />} />
        <Route path="/trading" element={<TradingRoom />} />
        <Route path="/learning" element={<Learning />} />
        <Route path="/downloads" element={<LinkGenerator />} />
      </Routes>
    </Router>
  )
}

export default App
