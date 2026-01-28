# 🚀 CTF Toolkit Web Interface

A sleek, modern web-based command center for executing your CTF/pentesting tools through a beautiful graphical interface.

![CTF Toolkit Interface](file:///C:/Users/User/.gemini/antigravity/brain/3924689e-6873-4fc6-a4d3-f395e2776e14/ctf_toolkit_interface_1768592242471.png)

## ✨ Features

### 🎨 Modern UI/UX
- **Beautiful Dark Theme** - Eye-friendly dark mode with vibrant gradients
- **CSS3 Animations** - Smooth transitions and hover effects
- **Responsive Design** - Works on desktop, tablet, and mobile
- **Category Filtering** - Filter tools by category (Discovery, Enumeration, Crypto, etc.)
- **Real-time Output** - See tool results immediately in the interface

### 🛠️ Integrated Tools (11 Total)

**Discovery Tools:**
- Network Discovery - Multi-threaded ping sweeps
- Port Scanner - Fast TCP port enumeration

**Enumeration Tools:**
- Nmap Enumeration - Automated nmap scans
- Web Reconnaissance - HTTP header analysis & CMS detection

**Crypto Tools:**
- Decoder Ring - Base64, URL, Hex, ROT13 encoding/decoding
- Hash Identifier - Hash type detection with hashcat modes

**Exploitation Tools:**
- Reverse Shell Generator - Multi-language shell payloads
- File Transfer Helper - Linux/Windows file transfer commands
- SSH Tunnel Builder - Local, remote, and dynamic tunnels

**Vulnerability Assessment:**
- CVE Checker - CISA KEV catalog integration
- UniFi CVE Checker - Specific UniFi vulnerability testing

## 🚀 Quick Start

### Installation

1. **Install Flask** (if not already installed):
```bash
pip install flask
```

2. **Start the server**:
```bash
python webserver.py
```

3. **Open your browser**:
Navigate to `http://localhost:5000`

### Usage

1. **Browse Tools** - Click on any tool card to open its interface
2. **Fill Parameters** - Enter required parameters (IP addresses, data, etc.)
3. **Execute** - Click the "Execute" button
4. **View Results** - Output appears in a formatted terminal-style box
5. **Copy Output** - Use the "Copy" button to copy results to clipboard

## 🎥 Demo

![Tool Execution Demo](file:///C:/Users/User/.gemini/antigravity/brain/3924689e-6873-4fc6-a4d3-f395e2776e14/demo_tool_execution_1768592251361.webp)

Example: Encoding "Hello CTF!" to Base64 using the Decoder Ring tool.

## 🎨 Design Features

### CSS3 Highlights
- **Gradient Backgrounds** - Dynamic multi-layer radial gradients
- **Glassmorphism Effects** - Modern blur and transparency
- **Smooth Animations** - Fade-in, slide-up, and rotation effects
- **Custom Scrollbars** - Themed scrollbar styling
- **Hover States** - Interactive button and card animations

### JavaScript Features
- **Dynamic Form Generation** - Forms built based on tool requirements
- **AJAX Requests** - Asynchronous tool execution
- **Category Filtering** - Client-side filtering without page reload
- **Modal System** - Clean modal dialogs for tool interaction
- **Copy to Clipboard** - One-click output copying

## 🔧 Technical Stack

- **Backend**: Python Flask
- **Frontend**: Vanilla HTML5, CSS3, JavaScript (no frameworks!)
- **Styling**: Pure CSS3 with advanced features
- **Icons**: Unicode characters (no external icon libraries)

## 📡 API Endpoints

### GET `/`
Serves the main web interface

### POST `/execute`
Executes a tool with provided parameters

**Request Body:**
```json
{
  "tool_id": "decoder_ring",
  "params": {
    "data": "Hello World",
    "operation": "b64enc"
  }
}
```

**Response:**
```json
{
  "success": true,
  "output": "SGVsbG8gV29ybGQ=",
  "return_code": 0,
  "command": "python decoder_ring.py --b64enc Hello World",
  "timestamp": "2026-01-16 14:36:45"
}
```

### GET `/api/tools`
Returns JSON of all available tools and their configurations

## 🎯 Use Cases

1. **CTF Competitions** - Quick access to common tools during competitions
2. **Penetration Testing** - Streamlined workflow for pentest engagements
3. **Learning** - Visual interface helps understand tool parameters
4. **Team Collaboration** - Share results easily via browser
5. **Remote Access** - Access tools from any device on your network

## 🔒 Security Notes

⚠️ **IMPORTANT**: This server runs in development mode and binds to `0.0.0.0` (all interfaces).

**For local use only:**
- Only use on trusted networks
- Do not expose to the internet
- Authentication is not implemented

**Production Deployment:**
If deploying to production:
1. Use a production WSGI server (gunicorn, uWSGI)
2. Implement authentication
3. Use HTTPS
4. Add rate limiting
5. Restrict allowed hosts

## 🎨 Customization

### Adding New Tools

Edit `webserver.py` and add to the `TOOLS` dictionary:

```python
"my_tool": {
    "name": "My Awesome Tool",
    "description": "Does awesome things",
    "script": "my_tool.py",
    "params": [
        {"name": "target", "type": "text", "placeholder": "192.168.1.1", "required": True}
    ],
    "category": "exploitation"
}
```

### Changing Colors

Edit the CSS variables in `templates/index.html`:

```css
:root {
    --primary: #6366f1;        /* Main accent color */
    --secondary: #ec4899;      /* Secondary accent */
    --dark: #0f172a;           /* Background */
    --text: #f1f5f9;           /* Text color */
}
```

## 📊 Performance

- **Load Time**: < 1 second
- **Tool Execution**: Depends on tool (most < 5 seconds)
- **Concurrent Users**: Handles multiple simultaneous tool executions
- **Resource Usage**: Minimal (Flask + Python tools)

## 🐛 Troubleshooting

**Server won't start:**
```bash
# Check if Flask is installed
pip show flask

# Check if port 5000 is available
netstat -ano | findstr :5000
```

**Tools not executing:**
- Ensure all Python scripts are in the same directory as `webserver.py`
- Check that scripts have correct permissions
- View browser console (F12) for error messages

**Blank output:**
- Check that the tool script runs correctly via command line first
- Look for Python errors in the terminal running the server

## 📝 File Structure

```
ctf_toolkit/
├── webserver.py           # Flask backend
├── templates/
│   └── index.html        # Web interface
├── decoder_ring.py       # Example tool
├── port_scanner.py       # Example tool
└── ... (other tools)
```

## 🎓 Tips & Tricks

1. **Category Filtering**: Use the category tabs to quickly find the tool you need
2. **Copy Output**: Use the copy button to easily paste results into reports
3. **Keyboard Shortcuts**: Press `ESC` to close modals
4. **Background Click**: Click outside a modal to close it
5. **URL Access**: Server is accessible from other devices on your network via `http://YOUR_IP:5000`

## 📜 License

Part of the CTF Toolkit - For authorized security testing only.

---

**Built with ❤️ for security professionals and CTF enthusiasts**

Last Updated: 2026-01-16
