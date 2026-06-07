/**
 * Frontend - Link Generator Component
 * Beautiful UI for downloading software with guides
 */

import React, { useState, useEffect } from 'react'
import axios from 'axios'

export default function LinkGenerator() {
  const [software, setSoftware] = useState('python')
  const [version, setVersion] = useState('3.11')
  const [systemInfo, setSystemInfo] = useState(null)
  const [linkData, setLinkData] = useState(null)
  const [loading, setLoading] = useState(false)
  const [allSoftware, setAllSoftware] = useState([])
  const [searchQuery, setSearchQuery] = useState('')

  // Fetch available software on component mount
  useEffect(() => {
    fetchSoftwareList()
    fetchSystemInfo()
  }, [])

  const fetchSoftwareList = async () => {
    try {
      const response = await axios.get('/api/links/list')
      setAllSoftware(response.data.software)
    } catch (error) {
      console.error('Error fetching software list:', error)
    }
  }

  const fetchSystemInfo = async () => {
    try {
      const response = await axios.get('/api/links/system-info')
      setSystemInfo(response.data.system)
    } catch (error) {
      console.error('Error fetching system info:', error)
    }
  }

  const getDownloadLink = async (e) => {
    e.preventDefault()
    setLoading(true)

    try {
      const response = await axios.get(`/api/links/download/${software}`, {
        params: { version }
      })
      setLinkData(response.data)
    } catch (error) {
      console.error('Error fetching download link:', error)
      alert('Error: ' + (error.response?.data?.message || error.message))
    } finally {
      setLoading(false)
    }
  }

  const handleSearch = async (e) => {
    e.preventDefault()
    if (!searchQuery.trim()) return

    try {
      const response = await axios.post('/api/links/search', {
        query: searchQuery
      })
      if (response.data.results.length > 0) {
        setSoftware(response.data.results[0].id)
      }
    } catch (error) {
      console.error('Error searching:', error)
    }
  }

  const currentSoftware = allSoftware.find(s => s.id === software)

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-8">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            ⬇️ Smart Download Manager
          </h1>
          <p className="text-lg text-gray-600">
            सही software, सही version, आपके system के लिए
          </p>
        </div>

        {/* System Info */}
        {systemInfo && (
          <div className="bg-white p-6 rounded-lg shadow-md mb-8 border-l-4 border-blue-500">
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-sm font-semibold text-gray-500 uppercase">आपका System</h3>
                <p className="text-2xl font-bold text-gray-900 mt-1">
                  {systemInfo.display} • {systemInfo.nodeVersion}
                </p>
              </div>
              <div className="text-4xl">💻</div>
            </div>
          </div>
        )}

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column - Search & Selection */}
          <div className="lg:col-span-1">
            <div className="bg-white p-6 rounded-lg shadow-md sticky top-8">
              {/* Search */}
              <form onSubmit={handleSearch} className="mb-6">
                <input
                  type="text"
                  placeholder="Search software..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 mb-2"
                />
                <button
                  type="submit"
                  className="w-full bg-blue-500 text-white py-2 rounded-lg hover:bg-blue-600 transition"
                >
                  🔍 Search
                </button>
              </form>

              {/* Software List */}
              <div className="space-y-2">
                <h3 className="font-semibold text-gray-700 mb-3">Available Software:</h3>
                {allSoftware.map((sw) => (
                  <button
                    key={sw.id}
                    onClick={() => {
                      setSoftware(sw.id)
                      setVersion(sw.versions[0]?.version)
                    }}
                    className={`w-full text-left px-4 py-3 rounded-lg transition ${
                      software === sw.id
                        ? 'bg-blue-500 text-white shadow-md'
                        : 'bg-gray-100 text-gray-900 hover:bg-gray-200'
                    }`}
                  >
                    <span className="text-xl mr-2">{sw.icon}</span>
                    <span className="font-medium">{sw.name}</span>
                  </button>
                ))}
              </div>
            </div>
          </div>

          {/* Right Column - Details & Download */}
          <div className="lg:col-span-2">
            {currentSoftware && (
              <form onSubmit={getDownloadLink} className="bg-white p-8 rounded-lg shadow-md mb-8">
                {/* Software Info */}
                <div className="mb-8 pb-8 border-b-2 border-gray-200">
                  <h2 className="text-3xl font-bold text-gray-900 mb-2">
                    {currentSoftware.icon} {currentSoftware.name}
                  </h2>
                  <p className="text-gray-600">{currentSoftware.description}</p>
                </div>

                {/* Version Selection */}
                <div className="mb-8">
                  <label className="block text-sm font-semibold text-gray-700 mb-3">
                    Version:
                  </label>
                  <div className="grid grid-cols-2 gap-3">
                    {currentSoftware.versions.map((v) => (
                      <button
                        key={v.version}
                        type="button"
                        onClick={() => setVersion(v.version)}
                        className={`px-4 py-3 rounded-lg font-medium transition ${
                          version === v.version
                            ? 'bg-blue-500 text-white shadow-md'
                            : 'bg-gray-100 text-gray-900 hover:bg-gray-200'
                        }`}
                      >
                        {v.version}
                        {v.latest && <span className="ml-2 text-xs bg-green-500 px-2 py-1 rounded text-white">Latest</span>}
                      </button>
                    ))}
                  </div>
                </div>

                {/* Download Button */}
                <button
                  type="submit"
                  disabled={loading}
                  className={`w-full py-4 rounded-lg font-bold text-white text-lg transition ${
                    loading
                      ? 'bg-gray-400 cursor-not-allowed'
                      : 'bg-green-500 hover:bg-green-600 shadow-lg'
                  }`}
                >
                  {loading ? '⏳ Processing...' : '⬇️ Get Download Link'}
                </button>
              </form>
            )}

            {/* Download Link Result */}
            {linkData && (
              <div className="space-y-6">
                {/* Download Section */}
                <div className="bg-gradient-to-r from-green-50 to-emerald-50 p-8 rounded-lg shadow-md border-2 border-green-500">
                  <h3 className="text-2xl font-bold text-green-900 mb-4">✅ Download Ready!</h3>
                  
                  <div className="mb-6">
                    <p className="text-sm text-gray-600 mb-2">Your System:</p>
                    <div className="bg-white px-4 py-2 rounded-lg border border-green-200">
                      <code className="text-blue-600 font-mono">{linkData.userOS}</code>
                    </div>
                  </div>

                  <a
                    href={linkData.downloadLink}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-block w-full bg-green-600 text-white font-bold py-4 px-6 rounded-lg hover:bg-green-700 transition text-center text-lg shadow-lg mb-4"
                  >
                    🌐 Download {linkData.software} {linkData.version}
                  </a>

                  {linkData.guide && (
                    <a
                      href={linkData.guide}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="block w-full bg-blue-600 text-white font-bold py-3 px-6 rounded-lg hover:bg-blue-700 transition text-center"
                    >
                      📖 Official Guide
                    </a>
                  )}
                </div>

                {/* Installation Guide */}
                {linkData.installGuide && (
                  <div className="bg-white p-8 rounded-lg shadow-md">
                    <h3 className="text-2xl font-bold text-gray-900 mb-4">📝 Installation Steps:</h3>
                    <div className="bg-gray-50 p-4 rounded-lg">
                      <pre className="text-sm text-gray-700 whitespace-pre-wrap font-mono">
                        {linkData.installGuide}
                      </pre>
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        {/* Recommended Setup Button */}
        <div className="mt-12 text-center">
          <button
            onClick={async () => {
              try {
                const response = await axios.get('/api/links/recommended-setup')
                console.log('Recommended setup:', response.data)
                alert('पूरी developer setup के लिए सभी links यहाँ हैं:\n' + 
                  response.data.recommended.map(s => `${s.icon} ${s.name}`).join('\n'))
              } catch (error) {
                console.error('Error:', error)
              }
            }}
            className="bg-purple-600 text-white font-bold py-3 px-8 rounded-lg hover:bg-purple-700 transition shadow-lg"
          >
            🎯 Complete Setup सभी Tools के साथ
          </button>
        </div>
      </div>
    </div>
  )
}
