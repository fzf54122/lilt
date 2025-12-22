# 🎨 Rich Utils

<div align="center">

**A feature-rich collection of utilities based on the Rich library, making command-line interfaces vivid and colorful**

[简体中文](README-zh.md) | **English**

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![Rich](https://img.shields.io/badge/Rich-13.0+-purple.svg)](https://rich.readthedocs.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

[📖 Quick Start](#-quick-start) • [✨ Core Features](#-core-features) • [📚 API Reference](#-api-reference) • [🔧 Advanced Configuration](#-advanced-configuration) • [🤝 Contributing](#-contributing)

</div>

## 🌟 Why Choose Rich Utils?

Rich Utils is a collection of utilities based on the Rich library, providing rich command-line interface enhancement features that make your command-line applications more beautiful and user-friendly.

<div align="center">

| 🎨 **Rich Colors** | ⚡ **Fast Development** | 📊 **Strong Visualization** | 🛠️ **Comprehensive Tools** |
|:---:|:---:|:---:|:---:|
| Beautiful interfaces based on Rich library | Unified interface, easy to use | Multiple visualization components | 15+ practical utilities |

</div>

## ✨ Core Features

### 📝 Logging
- **LoggerHandler** - Colorful log output
- **RotateLogHandler** - Log rotation functionality
- Support for different log levels and formats
- Dual output to file and console

### 📊 Visual Components
- **ProgressHandler** - Progress bar display
- **TableHandler** - Table data display
- **SpinnerHandler** - Loading animation effects
- **DashboardHandler** - Real-time dashboard
- **StatsHandler** - Statistical information display
- **SyntaxHighlightingHandler** - Code syntax highlighting
- **ColorGradientsHandler** - Color gradient effects

### 🛠️ Utility Tools
- **ColorHandler** - Color processing utilities
- **FileHandler** - File operation utilities
- **FormattingHandler** - Text formatting
- **MathHandler** - Mathematical calculation utilities
- **TimerHandler** - Timing functionality
- **LayoutHandler** - Interface layout management

## 📦 Technology Stack

| Component | Technology | Version Requirement |
|-----------|------------|---------------------|
| **Base Library** | Rich | 13.0+ |
| **File Monitoring** | watchfiles | - |
| **Python Version** | Python | 3.12+ |

## 📁 Project Structure

```
rich_utils/
├── __init__.py                 # Package initialization
├── handler.py                  # Unified utility entry
├── enums.py                    # Module enum definitions
├── config.py                   # Configuration management
├── core/                       # Core functionality modules
│   ├── __init__.py            # Core module initialization
│   ├── base_handler.py        # Base handler class
│   ├── logger.py              # Log handler
│   ├── progress.py            # Progress bar handler
│   ├── table.py               # Table handler
│   ├── syntax_highlighting.py # Syntax highlighting handler
│   ├── layout.py              # Layout handler
│   ├── spinner.py             # Spinner handler
│   ├── color_gradients.py     # Color gradients handler
│   ├── dashboard.py           # Dashboard handler
│   ├── stats.py               # Stats handler
│   ├── timer.py               # Timer handler
│   └── rotate_log.py          # Rotate log handler
└── utils/                     # Utility modules
    ├── __init__.py            # Utility module initialization
    ├── color.py               # Color utilities
    ├── file.py                # File utilities
    ├── formatting.py          # Formatting utilities
    └── math.py                # Math utilities
```

## 🚀 Quick Start

### ⚡ Installation

```bash
# Clone the project
git clone https://github.com/fzf54122/rich-utils.git
cd rich-utils

# Install dependencies
pip install -e .
```

### 💻 Basic Usage

#### 1. Logging

```python
from rich_utils import RichToolbox

# Create logger utility
logger = RichToolbox('log')

# Record logs
logger.handle("Hello, Rich Utils!")
logger.handle("This is an info log", level="info")
logger.handle("This is a warning log", level="warning")
logger.handle("This is an error log", level="error")
```

#### 2. Progress Bar

```python
from rich_utils import RichToolbox
import time

# Create progress bar utility
progress = RichToolbox('progress')

# Display progress bar
for i in range(10):
    progress.handle(total=10, message=f"Progress: {i+1}/10")
    time.sleep(0.5)
```

#### 3. Table Display

```python
from rich_utils import RichToolbox

# Create table utility
table = RichToolbox('table')

# Display table
headers = ["Name", "Age", "Profession"]
rows = [
    ["Zhang San", "25", "Engineer"],
    ["Li Si", "30", "Designer"],
    ["Wang Wu", "35", "Product Manager"]
]
table.handle(headers=headers, rows=rows)
```

## 📚 API Reference

### RichToolbox Class

Unified utility entry class that creates different utility handlers by specifying the action parameter.

```python
from rich_utils import RichToolbox

# Create utility instance
tool = RichToolbox(action, config=None)
```

#### Parameters
- `action`: Utility type, available values: `log`, `progress`, `table`, `syntax_highlighting`, `layout`, `spinner`, `color_gradients`, `dashboard`, `stats`, `timer`, `rotate_log`, `color`, `file`, `formatting`, `math`
- `config`: Configuration object (optional)

#### Methods
- `handle(**kwargs)`: Execute the core functionality of the utility, parameters vary depending on the utility type

### Supported Utility Types

| Utility Type | Description | Main Parameters |
|--------------|-------------|----------------|
| log | Logging | message, level |
| progress | Progress bar | total, message |
| table | Table display | headers, rows |
| syntax_highlighting | Syntax highlighting | text |
| spinner | Loading animation | message |
| color_gradients | Color gradients | text |
| dashboard | Dashboard | data |
| stats | Statistical information | data |
| timer | Timing functionality | interval |
| rotate_log | Log rotation | message, file_path |
| color | Color utilities | text, color_code |
| file | File utilities | file_path, data |
| formatting | Formatting utilities | text, style |
| math | Math utilities | number |

## 🔧 Advanced Configuration

### Custom Configuration

```python
from rich_utils import RichToolbox
from rich_utils.config import RichConfig

# Create custom configuration
config = RichConfig()
config.update_config("logger", {
    "level": "debug",
    "log_format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "log_file": "app.log"
})

# Use custom configuration
logger = RichToolbox('log', config)
logger.handle("This is a debug log", level="debug")
```

### Chained Calls

```python
from rich_utils import RichToolbox

# Create utility instance
logger = RichToolbox('log')

# Chained calls
logger.handle("First log").handle("Second log", level="warning").handle("Third log", level="error")
```

## 📦 Dependencies

- **Rich** - Command-line rich text library
- **watchfiles** - File monitoring library

## 🤝 Contributing

Contributions are welcome! Please submit Issues and Pull Requests to help improve this project.

### Contribution Process

1. Fork the project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 💖 Acknowledgments

- Thanks to [Rich](https://github.com/Textualize/rich) for providing an excellent command-line rich text library
- Thanks to all developers who use and support this project!

> 🚀 **Get Started**: Follow the quick start guide to experience the powerful features of Rich Utils in minutes!