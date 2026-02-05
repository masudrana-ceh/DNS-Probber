#!/usr/bin/env python3
"""
╔════════════════════════════════════════════════════════════════╗
║                        DNSPROBE v1.0                          ║
║                  DNS Reconnaissance Tool                       ║
╠════════════════════════════════════════════════════════════════╣
║ Built By: MRx1 (Masud Rana)                                  ║
║ Powered by: The PenTrix                                       ║
║ Purpose: Comprehensive DNS enumeration and reconnaissance     ║
╚════════════════════════════════════════════════════════════════╝
"""

import dns.resolver
import dns.reversename
import sys
from typing import List, Dict, Any
from tabulate import tabulate


# ANSI Color Codes
class Color:
    """ANSI color codes for terminal output."""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ORANGE = '\033[38;5;208m'
    PURPLE = '\033[35m'
    GRAY = '\033[90m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'


def check_dns_record(domain: str, record_type: str) -> List[str]:
    """Check specific DNS record type for domain."""
    try:
        answers = dns.resolver.resolve(domain, record_type)
        return [str(answer) for answer in answers]
    except dns.resolver.NXDOMAIN:
        return []
    except dns.resolver.NoAnswer:
        return []
    except dns.resolver.Timeout:
        return []
    except dns.resolver.NoNameservers:
        return []
    except Exception as e:
        return []


def get_dns_info(domain: str) -> Dict[str, Any]:
    """Get comprehensive DNS information for a domain."""
    info = {
        'domain': domain,
        'a_records': check_dns_record(domain, 'A'),
        'aaaa_records': check_dns_record(domain, 'AAAA'),
        'mx_records': check_dns_record(domain, 'MX'),
        'txt_records': check_dns_record(domain, 'TXT'),
        'ns_records': check_dns_record(domain, 'NS'),
        'cname_records': check_dns_record(domain, 'CNAME'),
        'soa_record': check_dns_record(domain, 'SOA'),
        'status': 'alive'
    }
    
    # Check if domain is dead (NXDOMAIN)
    if not any([info['a_records'], info['aaaa_records']]):
        info['status'] = 'dead or misconfigured'
    
    return info


def print_banner():
    """Display tool banner with colors."""
    banner = f"""
{Color.CYAN}╔════════════════════════════════════════════════════════════════╗
║{Color.BOLD}{Color.YELLOW}                        DNSPROBE v1.0{Color.END}{Color.CYAN}                          ║
║{Color.BOLD}{Color.GREEN}                  DNS Reconnaissance Tool{Color.END}{Color.CYAN}                       ║
╠════════════════════════════════════════════════════════════════╣
║{Color.ORANGE} Built By: MRx1 (Masud Rana){Color.END}{Color.CYAN}                                  ║
║{Color.ORANGE} Powered by: The PenTrix{Color.END}{Color.CYAN}                                       ║
╚════════════════════════════════════════════════════════════════╝{Color.END}
    """
    print(banner)


def main():
    if len(sys.argv) != 2:
        print_banner()
        print(f"{Color.RED}[!] Missing domain argument!{Color.END}")
        print(f"{Color.CYAN}Usage:{Color.END} python dnsprobe.py <domain>")
        print(f"{Color.CYAN}Example:{Color.END} python dnsprobe.py google.com")
        sys.exit(1)
    
    domain = sys.argv[1]
    print_banner()
    
    print(f"{Color.BLUE}{Color.BOLD}[*] Probing DNS records for: {Color.CYAN}{domain}{Color.END}\n")
    
    result = get_dns_info(domain)
    
    # Check status
    if result['status'] == 'dead or misconfigured':
        print(f"{Color.RED}[!] Status: DEAD or MISCONFIGURED{Color.END}\n")
        return
    
    # Prepare data for table
    table_data = []
    
    # A Records
    if result['a_records']:
        for i, record in enumerate(result['a_records']):
            if i == 0:
                table_data.append([f"{Color.GREEN}A{Color.END}", record])
            else:
                table_data.append(["", record])
    
    # AAAA Records
    if result['aaaa_records']:
        for i, record in enumerate(result['aaaa_records']):
            if i == 0:
                table_data.append([f"{Color.BLUE}AAAA{Color.END}", record])
            else:
                table_data.append(["", record])
    
    # MX Records
    if result['mx_records']:
        for i, record in enumerate(result['mx_records']):
            if i == 0:
                table_data.append([f"{Color.YELLOW}MX{Color.END}", record])
            else:
                table_data.append(["", record])
    
    # NS Records
    if result['ns_records']:
        for i, record in enumerate(result['ns_records']):
            if i == 0:
                table_data.append([f"{Color.PURPLE}NS{Color.END}", record])
            else:
                table_data.append(["", record])
    
    # CNAME Records
    if result['cname_records']:
        for i, record in enumerate(result['cname_records']):
            if i == 0:
                table_data.append([f"{Color.ORANGE}CNAME{Color.END}", record])
            else:
                table_data.append(["", record])
    
    # TXT Records
    if result['txt_records']:
        for i, record in enumerate(result['txt_records']):
            if i == 0:
                table_data.append([f"{Color.HEADER}TXT{Color.END}", record[:80] + "..." if len(record) > 80 else record])
            else:
                table_data.append(["", record[:80] + "..." if len(record) > 80 else record])
    
    # SOA Record
    if result['soa_record']:
        for i, record in enumerate(result['soa_record']):
            if i == 0:
                table_data.append([f"{Color.RED}SOA{Color.END}", record[:80] + "..." if len(record) > 80 else record])
            else:
                table_data.append(["", record[:80] + "..." if len(record) > 80 else record])
    
    # Print table
    if table_data:
        headers = [f"{Color.BOLD}{Color.CYAN}Record Type{Color.END}", f"{Color.BOLD}{Color.CYAN}Value{Color.END}"]
        print(tabulate(table_data, headers=headers, tablefmt="fancy_grid", stralign="left"))
        print(f"\n{Color.GREEN}[+] Successfully retrieved DNS records{Color.END}\n")
    else:
        print(f"{Color.YELLOW}[!] No DNS records found{Color.END}\n")


if __name__ == "__main__":
    main()
