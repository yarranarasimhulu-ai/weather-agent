import React, { useState, useEffect, useRef } from 'react';
import { Send, Bot, User } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { useWeatherStore } from '../store/useWeatherStore';
import { WS_BASE_URL } from '../services/api';

import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';

export const ChatWindow: React.FC = () => {
  const { messages, addMessage, setMessages } = useWeatherStore();
  const [input, setInput] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const scrollRef = useRef<HTMLDivElement>(null);
  const ws = useRef<WebSocket | null>(null);

  useEffect(() => {
    // For demo purposes, using conversation ID 1
    ws.current = new WebSocket(`${WS_BASE_URL}/1`);
    
    ws.current.onmessage = (event) => {
      const data = JSON.parse(event.data);
      
      if (data.type === 'token') {
        setIsTyping(false);
        setMessages((prev) => {
          const lastMsg = prev[prev.length - 1];
          if (lastMsg && lastMsg.role === 'assistant' && !lastMsg.isFinal) {
            const updated = [...prev];
            updated[updated.length - 1] = { ...lastMsg, content: lastMsg.content + data.content };
            return updated;
          } else {
            return [...prev, { role: 'assistant', content: data.content, isFinal: false }];
          }
        });
      } else if (data.type === 'status') {
        setIsTyping(true);
      } else if (data.type === 'message') {
        setIsTyping(false);
        setMessages((prev) => {
          const updated = [...prev];
          const lastIndex = updated.length - 1;
          if (lastIndex >= 0 && updated[lastIndex].role === 'assistant') {
            updated[lastIndex] = { role: 'assistant', content: data.content, isFinal: true };
            return updated;
          }
          return [...prev, { role: 'assistant', content: data.content, isFinal: true }];
        });
      }
    };

    return () => ws.current?.close();
  }, []);

  useEffect(() => {
    scrollRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, isTyping]);

  const sendMessage = () => {
    if (!input.trim() || !ws.current) return;
    
    const userMsg = { role: 'user' as const, content: input };
    addMessage(userMsg);
    ws.current.send(JSON.stringify({ message: input }));
    setInput('');
  };

  return (
    <div className="glass flex flex-col h-[600px] w-full max-w-2xl">
      <div className="p-4 border-b border-white/10 flex items-center gap-2">
        <div className="w-3 h-3 bg-green-500 rounded-full animate-pulse" />
        <h3 className="font-semibold text-lg">AI Weather Agent</h3>
      </div>
      
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((msg, i) => (
          <motion.div
            key={i}
            initial={{ opacity: 0, x: msg.role === 'user' ? 20 : -20 }}
            animate={{ opacity: 1, x: 0 }}
            className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div className={`flex items-start gap-2 max-w-[80%] ${msg.role === 'user' ? 'flex-row-reverse' : ''}`}>
              <div className={`p-2 rounded-full ${msg.role === 'user' ? 'bg-blue-600' : 'bg-purple-600'}`}>
                {msg.role === 'user' ? <User size={18} /> : <Bot size={18} />}
              </div>
              <div className={`p-3 rounded-2xl ${msg.role === 'user' ? 'bg-blue-500/20 rounded-tr-none' : 'bg-purple-500/20 rounded-tl-none border border-white/5'}`}>
                <div className="prose prose-invert max-w-none text-sm leading-relaxed">
                  <ReactMarkdown 
                    remarkPlugins={[remarkGfm]}
                    components={{
                      p: ({node, ...props}) => <p className="mb-2 last:mb-0" {...props} />,
                      ul: ({node, ...props}) => <ul className="list-disc ml-4 mb-2" {...props} />,
                      ol: ({node, ...props}) => <ol className="list-decimal ml-4 mb-2" {...props} />,
                    }}
                  >
                    {msg.content}
                  </ReactMarkdown>
                </div>
              </div>
            </div>
          </motion.div>
        ))}
        
        {isTyping && (
          <div className="flex justify-start">
            <div className="bg-purple-500/20 p-3 rounded-2xl flex gap-1">
              <span className="w-1.5 h-1.5 bg-white/50 rounded-full animate-bounce" />
              <span className="w-1.5 h-1.5 bg-white/50 rounded-full animate-bounce [animation-delay:0.2s]" />
              <span className="w-1.5 h-1.5 bg-white/50 rounded-full animate-bounce [animation-delay:0.4s]" />
            </div>
          </div>
        )}
        <div ref={scrollRef} />
      </div>
      
      <div className="p-4 border-t border-white/10 flex gap-2">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
          placeholder="Ask about the weather..."
          className="flex-1 bg-white/5 border border-white/10 rounded-xl px-4 py-2 focus:outline-none focus:border-blue-500 transition-colors"
        />
        <button 
          onClick={sendMessage}
          className="bg-blue-600 hover:bg-blue-500 p-2 rounded-xl transition-colors"
        >
          <Send size={20} />
        </button>
      </div>
    </div>
  );
};
