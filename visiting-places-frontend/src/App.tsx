import { useState, useEffect } from 'react'
import { Search, MapPin, Star, ArrowLeft, Globe, ChevronRight } from 'lucide-react'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

interface City {
  id: string
  name: string
  country: string
  description: string
  image: string
  place_count: number
}

interface Place {
  id: number
  name: string
  description: string
  category: string
  rating: number
  image: string
}

interface CityDetail {
  id: string
  name: string
  country: string
  description: string
  image: string
  places: Place[]
}

function App() {
  const [cities, setCities] = useState<City[]>([])
  const [selectedCity, setSelectedCity] = useState<CityDetail | null>(null)
  const [searchQuery, setSearchQuery] = useState('')
  const [loading, setLoading] = useState(true)
  const [view, setView] = useState<'cities' | 'places'>('cities')

  useEffect(() => {
    fetchCities()
  }, [])

  useEffect(() => {
    const timer = setTimeout(() => {
      fetchCities(searchQuery)
    }, 300)
    return () => clearTimeout(timer)
  }, [searchQuery])

  const fetchCities = async (search?: string) => {
    try {
      const url = search
        ? `${API_URL}/api/cities?search=${encodeURIComponent(search)}`
        : `${API_URL}/api/cities`
      const res = await fetch(url)
      const data = await res.json()
      setCities(data.cities)
      setLoading(false)
    } catch (err) {
      console.error('Failed to fetch cities:', err)
      setLoading(false)
    }
  }

  const fetchCityDetail = async (cityId: string) => {
    try {
      setLoading(true)
      const res = await fetch(`${API_URL}/api/cities/${cityId}`)
      const data: CityDetail = await res.json()
      setSelectedCity(data)
      setView('places')
      setLoading(false)
    } catch (err) {
      console.error('Failed to fetch city details:', err)
      setLoading(false)
    }
  }

  const goBack = () => {
    setView('cities')
    setSelectedCity(null)
  }

  const renderStars = (rating: number) => {
    return (
      <div className="flex items-center gap-1">
        <Star className="w-4 h-4 fill-yellow-400 text-yellow-400" />
        <span className="text-sm font-medium text-gray-700">{rating}</span>
      </div>
    )
  }

  if (loading && cities.length === 0) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-indigo-50 flex items-center justify-center">
        <div className="text-center">
          <Globe className="w-16 h-16 text-blue-500 animate-spin mx-auto mb-4" />
          <p className="text-xl text-gray-600">Loading amazing places...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-indigo-50">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-md border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              {view === 'places' && (
                <button
                  onClick={goBack}
                  className="p-2 hover:bg-gray-100 rounded-full transition-colors"
                >
                  <ArrowLeft className="w-5 h-5 text-gray-600" />
                </button>
              )}
              <div className="flex items-center gap-2">
                <Globe className="w-8 h-8 text-blue-600" />
                <h1 className="text-2xl font-bold bg-gradient-to-r from-blue-600 to-indigo-600 bg-clip-text text-transparent">
                  World Explorer
                </h1>
              </div>
            </div>
            {view === 'cities' && (
              <div className="relative w-72">
                <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
                <input
                  type="text"
                  placeholder="Search cities or countries..."
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                  className="w-full pl-10 pr-4 py-2 bg-gray-100 border border-gray-200 rounded-full text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all"
                />
              </div>
            )}
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {view === 'cities' ? (
          <>
            {/* Hero Section */}
            <div className="text-center mb-12">
              <h2 className="text-4xl font-bold text-gray-900 mb-3">
                Discover Amazing Places
              </h2>
              <p className="text-lg text-gray-600 max-w-2xl mx-auto">
                Explore the most popular visiting places in cities around the world.
                Click on any city to see its top attractions.
              </p>
            </div>

            {/* Cities Grid */}
            {cities.length === 0 ? (
              <div className="text-center py-16">
                <MapPin className="w-16 h-16 text-gray-300 mx-auto mb-4" />
                <p className="text-xl text-gray-500">No cities found matching your search.</p>
              </div>
            ) : (
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
                {cities.map((city) => (
                  <div
                    key={city.id}
                    onClick={() => fetchCityDetail(city.id)}
                    className="group cursor-pointer bg-white rounded-2xl shadow-sm hover:shadow-xl transition-all duration-300 overflow-hidden border border-gray-100 hover:border-blue-200 hover:-translate-y-1"
                  >
                    <div className="relative h-48 overflow-hidden">
                      <img
                        src={city.image}
                        alt={city.name}
                        className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500"
                      />
                      <div className="absolute inset-0 bg-gradient-to-t from-black/50 to-transparent" />
                      <div className="absolute bottom-3 left-3 right-3">
                        <h3 className="text-xl font-bold text-white">{city.name}</h3>
                        <p className="text-sm text-white/90 flex items-center gap-1">
                          <MapPin className="w-3 h-3" />
                          {city.country}
                        </p>
                      </div>
                    </div>
                    <div className="p-4">
                      <p className="text-sm text-gray-600 line-clamp-2 mb-3">
                        {city.description}
                      </p>
                      <div className="flex items-center justify-between">
                        <span className="text-xs font-medium text-blue-600 bg-blue-50 px-3 py-1 rounded-full">
                          {city.place_count} places to visit
                        </span>
                        <ChevronRight className="w-4 h-4 text-gray-400 group-hover:text-blue-500 transition-colors" />
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </>
        ) : selectedCity ? (
          <>
            {/* City Detail Hero */}
            <div className="relative h-64 md:h-80 rounded-3xl overflow-hidden mb-8">
              <img
                src={selectedCity.image}
                alt={selectedCity.name}
                className="w-full h-full object-cover"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/30 to-transparent" />
              <div className="absolute bottom-6 left-6 right-6">
                <div className="flex items-center gap-2 mb-2">
                  <MapPin className="w-5 h-5 text-white/80" />
                  <span className="text-white/80 text-sm">{selectedCity.country}</span>
                </div>
                <h2 className="text-4xl font-bold text-white mb-2">
                  {selectedCity.name}
                </h2>
                <p className="text-white/90 max-w-2xl">
                  {selectedCity.description}
                </p>
              </div>
            </div>

            {/* Places Section */}
            <div className="mb-6">
              <h3 className="text-2xl font-bold text-gray-900 mb-1">
                Top Places to Visit
              </h3>
              <p className="text-gray-500">
                {selectedCity.places.length} popular attractions in {selectedCity.name}
              </p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {selectedCity.places.map((place) => (
                <div
                  key={place.id}
                  className="bg-white rounded-2xl shadow-sm hover:shadow-lg transition-all duration-300 overflow-hidden border border-gray-100 group"
                >
                  <div className="relative h-48 overflow-hidden">
                    <img
                      src={place.image}
                      alt={place.name}
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
                    />
                    <div className="absolute top-3 right-3">
                      <span className="bg-white/90 backdrop-blur-sm text-xs font-medium px-3 py-1 rounded-full text-gray-700 shadow-sm">
                        {place.category}
                      </span>
                    </div>
                  </div>
                  <div className="p-5">
                    <div className="flex items-start justify-between mb-2">
                      <h4 className="text-lg font-semibold text-gray-900 leading-tight">
                        {place.name}
                      </h4>
                      {renderStars(place.rating)}
                    </div>
                    <p className="text-sm text-gray-600 leading-relaxed">
                      {place.description}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          </>
        ) : null}
      </main>

      {/* Footer */}
      <footer className="bg-white/60 border-t border-gray-200 mt-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 text-center">
          <p className="text-sm text-gray-500">
            World Explorer - Discover amazing visiting places around the globe
          </p>
        </div>
      </footer>
    </div>
  )
}

export default App
