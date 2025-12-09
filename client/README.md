# Voice Agent Client

A voice agent client built with the `ConsoleTemplate` component from [voice-ui-kit](https://github.com/pipecat-ai/voice-ui-kit).

## Features

- Full-screen console interface
- WebRTC transport connection
- Audio-only interface (no video)
- Built-in theme support

## Quick Start

```bash
# Install dependencies
cd client
npm install

# Setup .env file
cp env.example .env

# Start development server
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) to view the application.


## Build

### Creating a Production Build

```bash
npm run build
```

This will create an optimized production build in the `.next/` directory.

### Starting the Production Server

```bash
npm start
```

This will start the Next.js production server on port 3000.

## Configuration

### Environment Variables

Configure your `.env` file with the following settings:

- `BOT_START_URL`: Backend API endpoint URL (default: `http://localhost:7860/api/offer`)
- `BOT_START_PUBLIC_API_KEY`: API key for backend authentication (must start with `pk_`)

## Framework

- **Next.js 15** with App Router
- **React 19**
- **TypeScript**
