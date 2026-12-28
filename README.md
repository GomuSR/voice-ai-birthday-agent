# AI Birthday Voice Assistant 🎙️

A browser-based real-time AI voice assistant built using WebRTC and the OpenAI Realtime API.

## What it does

The application simulates an incoming AI call.

1. The user opens the web application.
2. An incoming-call screen is displayed.
3. The user clicks **Answer**.
4. The browser requests microphone access.
5. A real-time WebRTC connection is established.
6. The AI speaks first with a birthday greeting.
7. The user can respond using their voice.
8. The AI continues the conversation in real time.

## Architecture

Browser  
↓  
WebRTC  
↓  
FastAPI Backend  
↓  
OpenAI Realtime API  
↓  
AI Voice Response  
↓  
Browser Speaker

## Technologies

- Python
- FastAPI
- WebRTC
- JavaScript
- HTML/CSS
- OpenAI Realtime API
- `gpt-realtime-2.1-mini`

## Key Features

- Real-time two-way voice conversation
- AI initiates the conversation
- Browser-based microphone input
- AI-generated voice response
- Mobile-friendly incoming-call interface
- No Twilio required for the browser version

## Security

The OpenAI API key is stored as an environment variable and is not included in the repository.

## Project Purpose

This project demonstrates how a real-time conversational voice agent can be built using WebRTC and a modern realtime AI model.
