# 🌈 pip-progress-bars

Beautiful, customizable animated progress bars for your pip installations!

## ✨ Features

- 🎨 **35+ Color Themes** - From purple_pink to cyberpunk neon
- 📊 **20+ Progress Bar Shapes** - Blocks, stars, hearts, and more
- ⚡ **Multiple Animation Speeds** - Smooth, fast, slow, or pulse
- 🔄 **Real-time Progress** - Tracks actual pip download and installation progress
- 🎯 **Drop-in Replacement** - Use `ppip` instead of `pip`

## 📦 Installation

```bash
pip install pip-progress-bars
```

## 🚀 Quick Start

Simply replace `pip` with `ppip`:

```bash
# Instead of: pip install numpy
ppip install numpy

# Instead of: pip install requests
ppip install requests --theme fire --shape stars
```

## 🎨 Customization

### Available Commands

```bash
ppip install <package>                    # Default purple_pink theme
ppip install <package> --theme rainbow    # Rainbow gradient
ppip install <package> --shape hearts     # Heart-shaped bars
ppip install <package> --speed fast       # Fast animation
ppip --list-styles                        # Show all available styles
```

### Color Themes

**Purple & Pink**
- `purple_pink` - Classic purple to pink gradient
- `lavender_dream` - Indigo to lavender fade
- `magenta_burst` - Vibrant magenta explosion

**Blue**
- `ocean_blue` - Deep ocean to sky blue
- `electric_blue` - Electric blue gradient
- `cyan_wave` - Teal to cyan waves
- `midnight` - Midnight blue mystery

**Green**
- `forest_green` - Deep forest to light green
- `neon_green` - Neon green glow
- `mint_fresh` - Fresh mint gradient
- `lime_punch` - Lime to yellow punch

**Red & Orange**
- `fire` - Burning fire effect
- `cherry_red` - Cherry red fade
- `sunset` - Beautiful sunset colors
- `volcano` - Volcanic eruption

**Multi-color**
- `rainbow` - Full rainbow spectrum
- `cotton_candy` - Sweet cotton candy
- `tropical` - Tropical paradise
- `aurora` - Northern lights
- `cyberpunk` - Cyberpunk neon

**And many more!**

### Progress Bar Shapes

- `blocks` `█` - Classic solid blocks
- `arrows` `►` - Arrow indicators
- `stars` `★` - Star symbols
- `hearts` `♥` - Heart symbols
- `dots` `●` - Circular dots
- `diamonds` `◆` - Diamond shapes
- `waves` `≈` - Wave patterns
- `hash` `#` - Hash marks
- And 12+ more shapes!

### Animation Speeds

- `smooth` - Smooth continuous fill (default)
- `fast` - Quick progress
- `slow` - Slow and steady
- `pulse` - Pulsing effect

## 📋 Examples

```bash
# Fire theme with arrows
ppip install numpy --theme fire --shape arrows

# Ocean theme with waves
ppip install pandas --theme ocean_blue --shape waves

# Cyberpunk style
ppip install requests --theme cyberpunk --shape stars --speed fast

# Rainbow hearts (perfect for npm refugees)
ppip install flask --theme rainbow --shape hearts
```

## 🔧 Using with Regular pip

The package creates a wrapper called `ppip` that you can use alongside regular `pip`. Your regular `pip` command remains unchanged.

```bash
# Use fancy progress bars
ppip install package-name

# Still works normally
pip install package-name
```

## 🎯 All pip Commands Supported

`ppip` supports all standard pip commands:

```bash
ppip install <package>
ppip uninstall <package>
ppip list
ppip show <package>
ppip freeze
ppip search <term>
# ... and all other pip commands
```

## 📸 Screenshots

```
🚀 Running: pip install numpy --progress-bar=ascii

📦 Downloading: numpy-1.24.3.tar.gz
Downloading numpy-1.24.3 [████████████████████████████████████████] 100%

📥 Installing: numpy
Installing packages [████████████████████████████████████████] 100%

✅ Successfully installed numpy-1.24.3
```

## 🛠️ Development

### Project Structure

```
pip-progress-bars/
├── pip_progress_bars/
│   ├── __init__.py
│   ├── cli.py              # Main CLI wrapper
│   └── progress_bars.py    # Progress bar renderer
├── setup.py
├── README.md
└── LICENSE
```

### Building from Source

```bash
# Clone the repository
git clone https://github.com/Haideransari444/pip-progress-bars.git
cd pip-progress-bars

# Install in development mode
pip install -e .

# Test it out
ppip install requests --theme rainbow --shape stars
```

## 📝 License

MIT License - feel free to use this in your projects!

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Add new color themes
- Create new progress bar shapes
- Improve animation styles
- Fix bugs
- Improve documentation

## ⚠️ Known Limitations

- Progress tracking works best with packages that provide download progress
- Some pip commands may not show animated progress bars
- Terminal must support ANSI color codes (most modern terminals do)

## 🙏 Acknowledgments

Built on top of the amazing `pip` package manager. Special thanks to the Python packaging community!

## 📧 Support

If you encounter any issues or have questions:
- Open an issue on [GitHub](https://github.com/Haideransari444/pip-progress-bars)
- Check out the [documentation](https://github.com/Haideransari444/pip-progress-bars)

## 💡 Tips

- Use `--list-styles` to see all available combinations
- Terminal with TrueColor support will show the best gradients
- Try different combinations to find your favorite style!

---

Made with ❤️ and lots of ████████████ progress bars