# Contributing to Network Ping Monitor

Thank you for considering contributing to this project! 🎉

## 💖 Ways to Contribute

### 1. **Financial Support**
If you find this tool useful, consider supporting its development:

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-Support-orange?style=for-the-badge&logo=buy-me-a-coffee)](https://www.buymeacoffee.com/yourusername)
[![PayPal](https://img.shields.io/badge/PayPal-Donate-blue?style=for-the-badge&logo=paypal)](https://paypal.me/yourusername)
[![GitHub Sponsors](https://img.shields.io/badge/GitHub-Sponsor-pink?style=for-the-badge&logo=github)](https://github.com/sponsors/yourusername)

Your donations help:
- 🚀 Speed up feature development
- 🐛 Faster bug fixes
- 📚 Better documentation
- 🎨 UI/UX improvements
- 🌍 Multi-language support

### 2. **Code Contributions**
- Fix bugs
- Add new features
- Improve performance
- Write tests
- Refactor code

### 3. **Documentation**
- Improve README
- Write tutorials
- Create video guides
- Translate documentation
- Add code comments

### 4. **Community Support**
- Answer questions in Issues
- Help others troubleshoot
- Share your use cases
- Write blog posts
- Create screenshots/videos

### 5. **Testing & Feedback**
- Report bugs
- Suggest features
- Test beta releases
- Provide usability feedback

## 🐛 Reporting Bugs

**Before submitting:**
1. Check existing [Issues](https://github.com/yourusername/network-ping-monitor/issues)
2. Update to the latest version
3. Collect debug information

**Bug Report Should Include:**
- Operating System & version
- Python version
- Error message (full traceback)
- Steps to reproduce
- Expected vs actual behavior
- Screenshots (if applicable)

## 💡 Suggesting Features

**Feature Request Should Include:**
- Clear use case description
- Why it's valuable
- Proposed implementation (optional)
- Examples from other tools (optional)

See [FEATURES_ROADMAP.md](FEATURES_ROADMAP.md) for planned features.

## 🔧 Development Setup

### Prerequisites
- Python 3.7+
- Git
- Text editor (VS Code recommended)

### Setup Steps

1. **Fork the repository**
   ```bash
   # Click "Fork" on GitHub
   ```

2. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/network-ping-monitor.git
   cd network-ping-monitor
   ```

3. **Create virtual environment**
   ```bash
   python -m venv .venv
   
   # Windows
   .venv\Scripts\activate
   
   # Linux/Mac
   source .venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/bug-description
   ```

6. **Make your changes**
   - Write clean, documented code
   - Follow existing code style
   - Test your changes

7. **Test locally**
   ```bash
   python main.py
   # Open http://localhost:5000
   # Test all affected functionality
   ```

8. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: description of your changes"
   ```
   
   **Commit Message Format:**
   - `Add: new feature description`
   - `Fix: bug description`
   - `Update: improvement description`
   - `Docs: documentation changes`
   - `Refactor: code restructuring`

9. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

10. **Create Pull Request**
    - Go to original repository
    - Click "New Pull Request"
    - Select your branch
    - Describe your changes
    - Link related issues

## 📝 Code Style Guidelines

### Python
- Follow PEP 8
- Use meaningful variable names
- Add docstrings to functions
- Keep functions focused and small
- Use type hints where helpful

```python
def ping_host(host: str, timeout: int = 2) -> dict:
    """
    Ping a single host and return the result.
    
    Args:
        host: hostname or IP address
        timeout: timeout in seconds
        
    Returns:
        dict with status, response_time, and error
    """
    # Implementation
```

### JavaScript
- Use modern ES6+ syntax
- Use const/let (not var)
- Add comments for complex logic
- Handle errors gracefully

### HTML/CSS
- Semantic HTML5
- Responsive design
- Accessibility (ARIA labels)
- Cross-browser compatible

## 🧪 Testing

Before submitting a PR:

1. **Manual Testing**
   - Test on your OS
   - Test with 1, 10, 100 servers
   - Test error conditions
   - Test all UI interactions

2. **Cross-platform** (if possible)
   - Windows
   - Linux
   - macOS

3. **Edge Cases**
   - Empty server list
   - Invalid IPs
   - Network disconnection
   - Very slow responses

## 📋 Pull Request Checklist

- [ ] Code follows project style
- [ ] Changes are tested locally
- [ ] Documentation updated (if needed)
- [ ] Commit messages are clear
- [ ] No unnecessary files included
- [ ] Screenshots added (for UI changes)

## 🎯 Priority Features

Looking to contribute but not sure what? Check these high-priority items:

1. **Search & Filter** - Add search box for servers
2. **Server Groups** - Organize servers into groups
3. **Dark Theme** - Add dark mode toggle
4. **Historical Charts** - Show response time graphs
5. **Scheduled Reports** - Automated email scheduling
6. **HTTP Monitoring** - Add HTTP/HTTPS endpoint checks
7. **Mobile App** - React Native mobile version
8. **Docker Support** - Containerize the application

## 🤝 Code Review Process

1. Maintainer reviews your PR
2. May request changes
3. Once approved, PR is merged
4. Your contribution is credited
5. Changes appear in next release

## 📜 License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

## ❓ Questions?

- Open an [Issue](https://github.com/yourusername/network-ping-monitor/issues)
- Email: your-email@example.com
- Discord: [Join our community](#)

## 🙏 Thank You!

Every contribution, no matter how small, makes this project better. We appreciate your support!

---

**Happy Contributing! 🚀**
