# 🌤️ AI Weather Agent

A futuristic, production-style AI Weather Agent built with **FastAPI**, **React (Vite)**, and **LangChain**. This application provides real-time weather updates, forecasts, and personalized lifestyle advice through an intelligent AI chat interface.

## 🚀 Features

- **Intelligent AI Chat**: Powered by OpenRouter (GPT-OSS), providing weather-aware conversations.
- **Live Weather Data**: Real-time updates from OpenWeatherMap API.
- **Futuristic UI**: Glassmorphism design with Framer Motion animations and Tailwind CSS.
- **Smart Tools**: Automatic tool calling for weather, forecasts, clothing recommendations, and travel advice.
- **Memory System**: Database-backed conversation history using PostgreSQL.
- **Real-time Streaming**: WebSocket support for instant AI responses.
- **Scalable Architecture**: Modular backend and reusable React components.

---

## 🛠️ Tech Stack

**Backend:**
- Python 3.11+
- FastAPI (REST & WebSockets)
- LangChain (AI Agent Framework)
- SQLAlchemy (Async PostgreSQL ORM)
- Pydantic (Settings & Validation)

**Frontend:**
- React (TypeScript)
- Vite
- Tailwind CSS (Styling)
- Zustand (State Management)
- Framer Motion (Animations)
- Lucide React (Icons)

**DevOps:**
- Docker & Docker Compose
- PostgreSQL

---

## 📂 Project Structure

```text
weather-agent/
├── backend/            # FastAPI Backend
│   ├── agents/         # AI Agent logic & definitions
│   ├── tools/          # Weather API & utility tools
│   ├── database/       # DB session & initialization
│   ├── models/         # SQLAlchemy models
│   ├── routes/         # REST API endpoints
│   ├── websocket/      # Real-time chat endpoints
│   └── ...
├── frontend/           # React Frontend
│   ├── src/
│   │   ├── components/ # Reusable UI components
│   │   ├── store/      # Zustand state stores
│   │   ├── services/   # API & WebSocket services
│   │   └── ...
├── docker-compose.yml  # Container orchestration
└── README.md           # Documentation
```

---

## ⚙️ Setup & Installation

### 1. Prerequisites
- Docker & Docker Compose
- Node.js & npm (for local frontend dev)
- Python 3.11+ (for local backend dev)

### 2. Get API Keys
- **OpenWeatherMap**: Get a free key at [openweathermap.org](https://openweathermap.org/)
- **OpenRouter**: Get a key at [openrouter.ai](https://openrouter.ai/)

### 3. Environment Variables
Create a `.env` file in the `backend/` directory:
```bash
cp backend/.env.example backend/.env
# Edit backend/.env with your actual keys
```

### 4. Running with Docker (Recommended)
```bash
docker-compose up --build
```
- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:8000`
- API Docs: `http://localhost:8000/docs`

### 5. Manual Setup (Local Development)

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
# Initialize Database
python -m backend.database.init_db
# Start Server
uvicorn main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

---

## 📝 API Usage Examples

- **Get Weather**: `GET /api/weather/{city}`
- **Get Forecast**: `GET /api/forecast/{city}`
- **Chat**: Connect via WebSocket to `ws://localhost:8000/ws/chat/{id}`

---

## 🚢 Deployment

### Render / Railway
1. Push your code to GitHub.
2. Connect your repository to Render or Railway.
3. Add your Environment Variables from `.env` to the platform's dashboard.
4. For the backend, use the start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`.
5. For the frontend, build with `npm run build` and serve the `dist` folder.

---

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License
MIT License
