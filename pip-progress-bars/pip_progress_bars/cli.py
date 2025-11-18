#!/usr/bin/env python3
import sys
import subprocess
import re
import threading
import time
from .progress_bars import ProgressBarRenderer, SHAPES, COLOR_THEMES, ANIMATION_STYLES

class PipProgressWrapper:
    """Wrapper for pip commands with custom progress bars"""
    
    def __init__(self, shape="blocks", theme="purple_pink", speed="smooth"):
        self.shape = shape
        self.theme = theme
        self.speed = speed
        self.renderer = None
        self.current_package = ""
        
    def parse_pip_output(self, line):
        """Parse pip output to extract progress information"""
        # Match download progress: "Downloading package-1.0.0.tar.gz (1.2 MB)"
        download_match = re.search(r'Downloading\s+(.+?)\s+\((.+?)\)', line)
        if download_match:
            self.current_package = download_match.group(1)
            return {'type': 'download_start', 'package': self.current_package}
        
        # Match "Collecting package" - pip 25+ format
        collecting_match = re.search(r'Collecting\s+(.+?)(?:\s+\(|$)', line)
        if collecting_match:
            self.current_package = collecting_match.group(1)
            return {'type': 'download_start', 'package': self.current_package}
        
        # Match installation progress
        install_match = re.search(r'Installing\s+collected\s+packages:\s+(.+)', line)
        if install_match:
            packages = install_match.group(1)
            return {'type': 'install_start', 'packages': packages}
        
        # Match progress percentage - multiple formats
        # Format 1: "━━━━ 45%"
        progress_match = re.search(r'(\d+)%', line)
        if progress_match and ('━' in line or '─' in line or '|' in line):
            percent = int(progress_match.group(1))
            return {'type': 'progress', 'percent': percent}
        
        # Format 2: Just percentage in download line
        if 'download' in line.lower() and progress_match:
            percent = int(progress_match.group(1))
            return {'type': 'progress', 'percent': percent}
        
        # Match completion
        if 'Successfully installed' in line:
            return {'type': 'complete', 'line': line}
        
        return None
    
    def run_pip_command(self, args):
        """Run pip command with custom progress bar"""
        # Prepare pip command with progress bar flag
        pip_args = ['pip'] + args
        
        # Disable pip's progress bar completely
        if '--progress-bar' not in ' '.join(args):
            pip_args.append('--progress-bar=off')
        
        # Disable pip's color output to avoid interference
        pip_args.append('--no-color')
        
        print(f"\nRunning: pip {' '.join(args)}\n")
        
        try:
            process = subprocess.Popen(
                pip_args,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True,
                bufsize=1
            )
            
            in_progress = False
            package_name = ""
            shown_messages = set()
            
            for line in iter(process.stdout.readline, ''):
                if not line:
                    break
                
                line = line.rstrip()
                
                # Only show important messages once
                if 'Collecting' in line and line not in shown_messages:
                    if not package_name:
                        match = re.search(r'Collecting\s+(.+?)(?:\s|$)', line)
                        if match:
                            package_name = match.group(1).split()[0]
                    shown_messages.add(line)
                
                if 'Downloading' in line and not in_progress:
                    in_progress = True
                    if self.renderer:
                        self.renderer.stop()
                    
                    print(f"📦 Downloading: {package_name if package_name else 'package'}")
                    self.renderer = ProgressBarRenderer(
                        shape=self.shape,
                        theme=self.theme,
                        speed=self.speed,
                        message="Downloading"
                    )
                    self.renderer.start()
                    # Simulate smooth progress
                    threading.Thread(target=self._smooth_progress, args=(90,), daemon=True).start()
                
                elif 'Installing collected packages' in line:
                    if self.renderer:
                        self.renderer.update_progress(100)
                        time.sleep(0.3)
                        self.renderer.stop()
                    
                    print(f"\n📥 Installing: {package_name if package_name else 'packages'}")
                    self.renderer = ProgressBarRenderer(
                        shape=self.shape,
                        theme=self.theme,
                        speed=self.speed,
                        message="Installing"
                    )
                    self.renderer.start()
                    threading.Thread(target=self._smooth_progress, args=(100,), daemon=True).start()
                
                elif 'Successfully installed' in line:
                    if self.renderer:
                        self.renderer.update_progress(100)
                        time.sleep(0.8)  # Longer pause to appreciate the completed bar
                        self.renderer.stop()
                    print(f"✅ {line}\n")
                
                elif 'Requirement already satisfied' in line:
                    if self.renderer:
                        self.renderer.stop()
                    print(f"✓ {line}")
                
                elif any(x in line for x in ['ERROR:', 'WARNING:']):
                    if self.renderer:
                        self.renderer.stop()
                    print(line)
            
            process.wait()
            
            if self.renderer:
                self.renderer.stop()
            
            return process.returncode
            
        except KeyboardInterrupt:
            print("\n\nInstallation interrupted by user\n")
            if self.renderer:
                self.renderer.stop()
            return 1
        except Exception as e:
            print(f"\nError: {e}\n")
            if self.renderer:
                self.renderer.stop()
            return 1
    
    def _smooth_progress(self, target):
        """Smoothly animate progress to target percentage"""
        if not self.renderer:
            return
        
        current = 0
        step = 3
        delay = 0.08
        
        while current < target and self.renderer and self.renderer.running:
            current = min(current + step, target)
            self.renderer.update_progress(current)
            time.sleep(delay)
        
        # Hold at target for a moment
        time.sleep(0.5)
    
    def _simulate_install_progress(self):
        """Simulate installation progress when actual progress isn't available"""
        if not self.renderer:
            return
        
        for i in range(20, 101, 10):
            time.sleep(0.2)
            if self.renderer and self.renderer.running:
                self.renderer.update_progress(i)
            else:
                break

def main():
    """Main CLI entry point"""
    if len(sys.argv) < 2:
        print("\n🎨 pip-progress-bars - Beautiful progress bars for pip!")
        print("\nUsage:")
        print("  ppip install <package>")
        print("  ppip install <package> --theme rainbow --shape stars")
        print("  ppip list")
        print("  ppip <any-pip-command>")
        print("\nOptions:")
        print("  --theme <name>    Choose color theme")
        print("  --shape <name>    Choose progress bar shape")
        print("  --speed <name>    Choose animation speed")
        print("  --list-styles     Show all available styles")
        print("\nExamples:")
        print("  ppip install numpy --theme fire --shape arrows")
        print("  ppip install requests --theme ocean_blue --shape waves")
        print("\n")
        return
    
    # Parse custom arguments
    args = sys.argv[1:]
    shape = "blocks"
    theme = "purple_pink"
    speed = "smooth"
    
    # Check for --list-styles
    if '--list-styles' in args:
        print("\n" + "="*70)
        print("AVAILABLE STYLES")
        print("="*70 + "\n")
        
        print("SHAPES:")
        for name in SHAPES.keys():
            print(f"  - {name}")
        
        print("\nTHEMES:")
        for name, data in COLOR_THEMES.items():
            print(f"  - {name:20s} ({data['description']})")
        
        print("\nSPEEDS:")
        for name in ANIMATION_STYLES.keys():
            print(f"  - {name}")
        
        print("\n" + "="*70 + "\n")
        return
    
    # Extract custom arguments
    if '--theme' in args:
        idx = args.index('--theme')
        if idx + 1 < len(args):
            theme = args[idx + 1]
            args.pop(idx)
            args.pop(idx)
    
    if '--shape' in args:
        idx = args.index('--shape')
        if idx + 1 < len(args):
            shape = args[idx + 1]
            args.pop(idx)
            args.pop(idx)
    
    if '--speed' in args:
        idx = args.index('--speed')
        if idx + 1 < len(args):
            speed = args[idx + 1]
            args.pop(idx)
            args.pop(idx)
    
    # Validate choices
    if shape not in SHAPES:
        print(f"⚠️  Unknown shape '{shape}', using default 'blocks'")
        shape = "blocks"
    
    if theme not in COLOR_THEMES:
        print(f"⚠️  Unknown theme '{theme}', using default 'purple_pink'")
        theme = "purple_pink"
    
    if speed not in ANIMATION_STYLES:
        print(f"⚠️  Unknown speed '{speed}', using default 'smooth'")
        speed = "smooth"
    
    # Create wrapper and run command
    wrapper = PipProgressWrapper(shape=shape, theme=theme, speed=speed)
    exit_code = wrapper.run_pip_command(args)
    sys.exit(exit_code)

if __name__ == "__main__":
    main()