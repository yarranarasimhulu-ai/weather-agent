import React, { useEffect, useState } from 'react';
import { Cloud, Search, MapPin } from 'lucide-react';
import { motion } from 'framer-motion';
import { WeatherCard } from './components/WeatherCard';
import { ForecastCard } from './components/ForecastCard';
import { ChatWindow } from './components/ChatWindow';
import { useWeatherStore } from './store/useWeatherStore';
import { weatherApi } from './services/api';
import './styles/globals.css';

function App() {
  const { city, setCity, currentWeather, setCurrentWeather, forecast, setForecast, isLoading, setLoading } = useWeatherStore();
  const [searchInput, setSearchInput] = useState('London');
  const [error, setError] = useState<string | null>(null);

  const fetchData = async (targetCity: string) => {
    setLoading(true);
    setError(null);
    try {
      const weatherRes = await weatherApi.getCurrentWeather(targetCity);
      setCurrentWeather(weatherRes.data);
      
      const forecastRes = await weatherApi.getForecast(targetCity);
      setForecast(forecastRes.data.forecasts);
      
      setCity(targetCity);
      setSearchInput('');
    } catch (err: any) {
      console.error('Error fetching weather data:', err);
      setError('City not found. Try a specific city like "Mumbai".');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchData('London');
  }, []);

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchInput.trim()) {
      fetchData(searchInput);
    }
  };

  return (
    <div className="min-h-screen p-4 md:p-8 max-w-7xl mx-auto">
      {/* Header */}
      <header className="flex flex-col md:flex-row justify-between items-center gap-4 mb-12">
        <div className="flex items-center gap-3">
          <div className="bg-blue-600 p-2 rounded-xl">
            <Cloud size={32} />
          </div>
          <h1 className="text-2xl font-bold tracking-tight">WEATHER<span className="text-blue-500">AGENT</span></h1>
        </div>

        <form onSubmit={handleSearch} className="relative w-full md:w-96">
          <Search className={`absolute left-3 top-1/2 -translate-y-1/2 ${isLoading ? 'animate-spin text-blue-500' : 'text-gray-400'}`} size={18} />
          <input
            value={searchInput}
            onChange={(e) => setSearchInput(e.target.value)}
            className={`w-full bg-white/5 border rounded-2xl py-3 pl-10 pr-4 focus:outline-none transition-all ${error ? 'border-red-500' : 'border-white/10 focus:border-blue-500'}`}
            placeholder="Search city (e.g. Mumbai)..."
          />
          {error && <p className="absolute -bottom-6 left-2 text-xs text-red-500 animate-pulse">{error}</p>}
        </form>
      </header>

      <main className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Left Column: Weather Stats */}
        <div className="lg:col-span-4 space-y-8">
          {currentWeather && <WeatherCard data={currentWeather} />}
          
          <motion.div 
            whileHover={{ scale: 1.02 }}
            transition={{ type: "spring", stiffness: 300 }}
            className="glass p-6 cursor-pointer"
          >
            <h3 className="text-lg font-semibold mb-4 flex items-center gap-2">
              <MapPin size={18} className="text-blue-500" /> Next 24 Hours
            </h3>
            <div className="flex gap-4 overflow-x-auto pb-2 scrollbar-hide">
              {forecast?.map((item, i) => (
                <ForecastCard key={i} data={item} />
              ))}
            </div>
          </motion.div>
        </div>

        {/* Right Column: AI Chat */}
        <div className="lg:col-span-8">
          <ChatWindow />
        </div>
      </main>
    </div>
  );
}

export default App;
