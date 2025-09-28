import sys
import subprocess

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 nmap_scanner.py <TARGET_IP>")
        sys.exit(1)
    
    target_ip = sys.argv[1]
    print(f"Target to be scanned: {target_ip}")
    print("-" * 50)
    print(f"Starting Nmap scan on {target_ip}...")
    print("-" * 50)

    try:
        result = subprocess.run(
            ["nmap", "-sV", target_ip], 
            capture_output=True, 
            text=True, 
            check=True
        )

        raw_output = result.stdout
        
        print("--- SCAN RESULTS ---")
        
        parsed_results = []
        for line in raw_output.splitlines():
            if "open" in line and "/tcp" in line:
                parts = line.split()
                if len(parts) >= 3:
                    port = parts[0]
                    state = parts[1]
                    service = parts[2]
                    version = " ".join(parts[3:])

                    port_info = {
                        "port": port,
                        "state": state,
                        "service": service,
                        "version": version
                    }
                    parsed_results.append(port_info)

        report_filename = f"scan_report_{target_ip}.txt"
        print(f"Saving report to {report_filename}...")

        with open(report_filename, "w") as file:
            file.write(f"--- Nmap Scan Report for {target_ip} ---\n\n")
            
            if not parsed_results:
                file.write("No open ports found.\n")
            else:
                for item in parsed_results:
                    file.write(f"Port: {item['port']:<18} State: {item['state']:<8} Service: {item['service']}\n")
                    if item['version']:
                        file.write(f"  Version: {item['version']}\n")
                    file.write("-" * 30 + "\n")

    except FileNotFoundError:
        print("Error: 'nmap' command not found. Please make sure Nmap is installed.")
    except subprocess.CalledProcessError as e:
        print("Failed to run Nmap. The target may be unreachable or root privileges may be required.")
        print(f"Nmap Error: {e.stderr}")

    finally:
        print("-" * 50)
        print("Scan finished.")

if __name__ == "__main__":
    main()
