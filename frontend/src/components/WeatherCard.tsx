import React from 'react';
import { Cloud, Droplets, Wind, Thermometer } from 'lucide-react';
import { motion } from 'framer-motion';

interface WeatherCardProps {
  data: {
    city: string;
    temperature: number;
    description: string;
    humidity: number;
    wind_speed: number;
    unit: string;
  };
}

export const WeatherCard: React.FC<WeatherCardProps> = ({ data }) => {
  return (
    <motion.div 
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      whileHover={{ scale: 1.02, boxShadow: "0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)" }}
      transition={{ type: "spring", stiffness: 300 }}
      className="glass p-6 w-full max-w-md cursor-pointer transition-shadow"
    >
      <div className="flex justify-between items-start">
        <div>
          <h2 className="text-3xl font-bold">{data.city}</h2>
          <p className="text-gray-400 capitalize">{data.description}</p>
        </div>
        <div className="text-5xl font-bold">{Math.round(data.temperature)}{data.unit}</div>
      </div>
      
      <div className="grid grid-cols-3 gap-4 mt-8">
        <div className="flex flex-col items-center">
          <Droplets className="text-blue-400 mb-2" />
          <span className="text-sm text-gray-400">Humidity</span>
          <span className="font-semibold">{data.humidity}%</span>
        </div>
        <div className="flex flex-col items-center">
          <Wind className="text-teal-400 mb-2" />
          <span className="text-sm text-gray-400">Wind</span>
          <span className="font-semibold">{data.wind_speed} m/s</span>
        </div>
        <div className="flex flex-col items-center">
          <Thermometer className="text-red-400 mb-2" />
          <span className="text-sm text-gray-400">Feels like</span>
          <span className="font-semibold">{Math.round(data.temperature)}{data.unit}</span>
        </div>
      </div>
    </motion.div>
  );
};
