import { create } from 'zustand';

interface Message {
  role: 'user' | 'assistant';
  content: string;
  isFinal?: boolean;
}

interface WeatherData {
  city: string;
  temperature: number;
  feels_like: number;
  humidity: number;
  description: string;
  wind_speed: number;
  unit: string;
}

interface WeatherState {
  currentWeather: WeatherData | null;
  forecast: any[] | null;
  messages: Message[];
  isLoading: boolean;
  city: string;
  setCurrentWeather: (weather: WeatherData) => void;
  setForecast: (forecast: any[]) => void;
  addMessage: (message: Message) => void;
  setMessages: (messages: Message[] | ((prev: Message[]) => Message[])) => void;
  setLoading: (loading: boolean) => void;
  setCity: (city: string) => void;
}

export const useWeatherStore = create<WeatherState>((set) => ({
  currentWeather: null,
  forecast: null,
  messages: [],
  isLoading: false,
  city: 'London',
  setCurrentWeather: (weather) => set({ currentWeather: weather }),
  setForecast: (forecast) => set({ forecast }),
  addMessage: (message) => set((state) => ({ messages: [...state.messages, message] })),
  setMessages: (updater) => set((state) => ({ 
    messages: typeof updater === 'function' ? updater(state.messages) : updater 
  })),
  setLoading: (loading) => set({ isLoading: loading }),
  setCity: (city) => set({ city }),
}));
