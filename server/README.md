# Voice Agent Server

A voice agent server built with Amazon Nova/Nova Sonic models and the Pipecat framework.

## Prerequisites

- Python 3.12 or higher
- [uv](https://docs.astral.sh/uv/) package manager

## Development Setup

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
   - Configure agent mode:
     - Options: `SpeechToSpeech` or `Pipeline`

## Running the Project

### Using uv

```bash
uv run server.py
```

### Using the virtual environment directly

```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
python server.py
```

## Development

### Adding Dependencies

```bash
uv add <package-name>
```

### Updating Dependencies

```bash
uv sync --upgrade
```

### Running in Development Mode

```bash
uv run python server.py
```

## Build

### Creating a Distribution

```bash
uv build
```

This will create distribution packages in the `dist/` directory.

## Project Structure

```
server/
├── server.py              # Main application entry point
├── pyproject.toml         # Project configuration and dependencies
├── uv.lock                # Locked dependency versions
├── index.html             # WebRTC client interface
├── env.example            # Environment variables template
├── bots/                  # Agent implementations
│   ├── __init__.py
│   ├── nova_sonic.py      # Nova Sonic agent implementation
│   ├── pipeline.py        # Pipeline agent implementation
│   └── tools/             # Agent tools and knowledge bases
│       ├── __init__.py
│       ├── sample_tools.py
│       └── aws_shanghai_summit_kb.md
└── README.md              # This file
```

## WebRTC ICE Servers Configuration

When implementing WebRTC in your project, **STUN** (Session Traversal Utilities for NAT) and **TURN** (Traversal Using Relays around NAT) 
servers are usually needed in cases where users are behind routers or firewalls.

In local networks (e.g., testing within the same home or office network), you usually don’t need to configure STUN or TURN servers. 
In such cases, WebRTC can often directly establish peer-to-peer connections without needing to traverse NAT or firewalls.

### What are STUN and TURN Servers?

- **STUN Server**: Helps clients discover their public IP address and port when behind a NAT (Network Address Translation) device like a router. This allows WebRTC to attempt direct peer-to-peer communication by providing the public-facing IP and port.
  
- **TURN Server**: Used as a fallback when direct peer-to-peer communication isn't possible due to strict NATs or firewalls. The TURN server relays media traffic between peers.

### Why are ICE Servers Important?

**ICE (Interactive Connectivity Establishment)** is a framework used by WebRTC to handle network traversal and NAT issues. The `iceServers` configuration provides a list of STUN and TURN servers that WebRTC uses to find the best way to connect two peers. 

### Example Configuration for ICE Servers

Here’s how you can configure a basic `iceServers` object in WebRTC for testing purposes, using Google's public STUN server:

```javascript
const config = {
  iceServers: [
    {
      urls: ["stun:stun.miwifi.com:3478", "stun:stun.l.google.com:19302"], // Public STUN servers
    }
  ],
};
```

> For testing, you can use public STUN servers (like Google's).

### 💡 Notes

- WebRTC requires a secure environment (HTTPS) for full functionality in production.
- For production deployments, consider using commercial WebRTC services or hosting your own using [LiveKit](https://github.com/livekit/livekit).