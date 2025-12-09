# Voice Agent

A voice agent demonstration using the Pipecat framework with Amazon Bedrock, Amazon Polly, and Amazon Transcribe services. This agent supports both Pipeline mode and Speech-to-Speech mode.

## 📌 Prerequisites

- Python **3.12+**
- Node.js **16+**
- [uv](https://docs.astral.sh/uv/) package manager
- AWS account with credentials
- Modern web browser with WebRTC support

## 🚀 Quick Start

### 1️⃣ Start the Server

#### 🔧 Set Up the Environment

1. Navigate to the server directory:
   ```bash
   cd server
   ```

2. Install dependencies using uv:
   ```bash
   uv sync
   ```
   This creates a virtual environment and installs all required dependencies including pipecat-ai with AWS, Nova Sonic, Silero, and WebRTC support.

3. Configure environment variables:
   - Copy `env.example` to `.env`:
   ```bash
   cp env.example .env
   ```
   - Add your AWS credentials:
     - `AWS_ACCESS_KEY_ID`: Your AWS access key
     - `AWS_SECRET_ACCESS_KEY`: Your AWS secret key
     - `AWS_REGION`: Your AWS region (e.g., `us-east-1`)
   - Configure agent mode (`SpeechToSpeech` or `Pipeline`)

#### ▶️ Run the Server

Using uv:
```bash
uv run server.py
```

Or using the virtual environment directly:
```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
python server.py
```

The server will start at `http://localhost:7860`

### 2️⃣ Start the Client

#### 🔧 Set Up the Client

1. Navigate to the client directory:
   ```bash
   cd client
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Configure environment variables:
   - Copy `env.example` to `.env`:
   ```bash
   cp env.example .env
   ```
   - Set the following variables:
     - `BOT_START_URL`: Backend API endpoint (default: `http://localhost:7860/api/offer`)
     - `BOT_START_PUBLIC_API_KEY`: API key for backend authentication (must start with `pk_`)

#### ▶️ Run the Client

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser to access the voice agent interface.

## 🏗️ Project Structure

```
voice-agent/
├── server/              # Python backend with Pipecat
│   ├── server.py       # Main application entry point
│   ├── bots/           # Bot implementations
│   ├── pyproject.toml  # Python dependencies
│   └── .env            # Server configuration
├── client/             # Next.js frontend
│   ├── src/            # React components
│   ├── package.json    # Node dependencies
│   └── .env            # Client configuration
└── README.md           # This file
```

## ✨ Features

### Server
- Amazon Nova/Nova Sonic model integration
- Pipecat framework for voice processing
- WebRTC transport support
- AWS Bedrock, Polly, and Transcribe integration

### Client
- Full-screen console interface built with [voice-ui-kit](https://github.com/pipecat-ai/voice-ui-kit)
- WebRTC transport connection
- Audio-only interface (no video)
- Built with Next.js 15, React 19, and TypeScript

## 📝 Notes

- **WebRTC Configuration**: STUN/TURN servers are usually not required in local networks. For production deployments across different networks, configure ICE servers appropriately.
- **Security**: WebRTC requires HTTPS in production environments for full functionality.
- For detailed server configuration including ICE servers, see [server/README.md](server/README.md).
- For client framework details, see [client/README.md](client/README.md).

## 📚 Additional Resources

- [Pipecat Framework Documentation](https://docs.pipecat.ai/)
- [Amazon Bedrock Documentation](https://docs.aws.amazon.com/bedrock/)
- [Voice UI Kit](https://github.com/pipecat-ai/voice-ui-kit)

Happy coding! 🎉