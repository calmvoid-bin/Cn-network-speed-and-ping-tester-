# main.py
import os
import platform

try:
    import speedtest
    
except ImportError:
    raise ImportError("speedtest-cli is not installed. Run: pip install speedtest-cli")

def check_connectivity(host):
    """Ping a host to check internet connectivity."""
    param = "-n 4" if platform.system() == "Windows" else "-c 4"
    response = os.system(f"ping {param} {host}")
    if response == 0:
        return True, f"{host} is reachable!"
    else:
        return False, f"{host} is not reachable."

def test_speed():
    """Run a speed test and return download/upload speeds in Mbps."""
    st = speedtest.Speedtest()
    st.get_best_server()
    download = st.download() / 1_000_000  # bits → Mbps
    upload = st.upload() / 1_000_000
    ping_val = st.results.ping
    return {"download": download, "upload": upload, "ping": ping_val}


# Only run this block if the file is executed directly, not when imported
if __name__ == "__main__":
    host = input("Enter the website or IP to check connectivity (e.g., google.com): ")
    status, message = check_connectivity(host)
    print(status, message)
    results = test_speed()
    print(f"Download: {results['download']:.2f} Mbps")
    print(f"Upload: {results['upload']:.2f} Mbps")
    print(f"Ping: {results['ping']} ms")
