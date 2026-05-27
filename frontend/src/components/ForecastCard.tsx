import React from 'react';
import { motion } from 'framer-motion';

interface ForecastCardProps {
  data: {
    time: string;
    temp: number;
    description: string;
  };
}

export const ForecastCard: React.FC<ForecastCardProps> = ({ data }) => {
  const time = new Date(data.time).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  
  return (
    <motion.div 
      whileHover={{ scale: 1.05 }}
      className="glass p-4 min-w-[120px] flex flex-col items-center gap-2"
    >
      <span className="text-xs text-gray-400">{time}</span>
      <span className="text-xl font-bold">{Math.round(data.temp)}°</span>
      <span className="text-[10px] text-center capitalize text-gray-400">{data.description}</span>
    </motion.div>
  );
};
