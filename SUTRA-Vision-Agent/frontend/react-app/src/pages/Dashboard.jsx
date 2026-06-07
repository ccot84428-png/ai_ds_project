/**
 * Dashboard Page
 */

import React, { useEffect, useState } from 'react'
import axios from 'axios'

export default function Dashboard() {
  const [stats, setStats] = useState({
    totalGuidance: 0,
    tradingSignals: 0,
    memorySaved: 0,
    successRate: 0
  })

  useEffect(() => {
    // Fetch dashboard stats
    const fetchStats = async () => {
      try {
        const response = await axios.get('/api/health')
        console.log('Dashboard ready:', response.data)
      } catch (error) {
        console.error('Error fetching stats:', error)
      }
    }

    fetchStats()
  }, [])

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 to-purple-50 p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-4xl font-bold text-gray-900 mb-8">
          🚀 SUTRA Vision Agent
        </h1>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          {/* Stats Cards */}
          <div className="bg-white p-6 rounded-lg shadow-md hover:shadow-lg transition">
            <div className="text-3xl font-bold text-indigo-600">{stats.totalGuidance}</div>
            <div className="text-gray-600">Guidance Sessions</div>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow-md hover:shadow-lg transition">
            <div className="text-3xl font-bold text-green-600">{stats.tradingSignals}</div>
            <div className="text-gray-600">Trading Signals</div>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow-md hover:shadow-lg transition">
            <div className="text-3xl font-bold text-blue-600">{stats.memorySaved}</div>
            <div className="text-gray-600">Memory Entries</div>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow-md hover:shadow-lg transition">
            <div className="text-3xl font-bold text-purple-600">{stats.successRate}%</div>
            <div className="text-gray-600">Success Rate</div>
          </div>
        </div>

        {/* Feature Sections */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="bg-white p-8 rounded-lg shadow-md">
            <h2 className="text-2xl font-bold mb-4">💻 Coding Guidance</h2>
            <p className="text-gray-600 mb-4">
              Get step-by-step guidance for coding, debugging, and development.
            </p>
            <button className="bg-indigo-600 text-white px-6 py-2 rounded-lg hover:bg-indigo-700 transition">
              Start Coding
            </button>
          </div>

          <div className="bg-white p-8 rounded-lg shadow-md">
            <h2 className="text-2xl font-bold mb-4">📈 Trading Room</h2>
            <p className="text-gray-600 mb-4">
              Live trading signals, market analysis, and risk management.
            </p>
            <button className="bg-green-600 text-white px-6 py-2 rounded-lg hover:bg-green-700 transition">
              Enter Trading
            </button>
          </div>

          <div className="bg-white p-8 rounded-lg shadow-md">
            <h2 className="text-2xl font-bold mb-4">📚 Learning</h2>
            <p className="text-gray-600 mb-4">
              Interactive learning with AI guidance and personalized help.
            </p>
            <button className="bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition">
              Start Learning
            </button>
          </div>

          <div className="bg-white p-8 rounded-lg shadow-md">
            <h2 className="text-2xl font-bold mb-4">⬇️ Smart Downloads</h2>
            <p className="text-gray-600 mb-4">
              Get optimized download links for all development tools.
            </p>
            <a href="/downloads" className="inline-block bg-purple-600 text-white px-6 py-2 rounded-lg hover:bg-purple-700 transition">
              Download Tools
            </a>
          </div>

          <div className="bg-white p-8 rounded-lg shadow-md">
            <h2 className="text-2xl font-bold mb-4">🧠 Memory Control</h2>
            <p className="text-gray-600 mb-4">
              Manage your AI memory, preferences, and learning history.
            </p>
            <button className="bg-purple-600 text-white px-6 py-2 rounded-lg hover:bg-purple-700 transition">
              Manage Memory
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
