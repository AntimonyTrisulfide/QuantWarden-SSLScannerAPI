from app.tls_basic import get_basic_tls
from sslyze import Scanner, ServerScanRequest
from sslyze.server_setting import ServerNetworkLocation


def scan_domain(domain: str, port: int = 443):
    basic = get_basic_tls(domain, port)

    # SSLyze scan
    scanner = Scanner()
    server_location = ServerNetworkLocation(hostname=domain, port=port)
    request = ServerScanRequest(server_location=server_location)
    scanner.queue_scans([request])

    result = None
    for r in scanner.get_results():
        result = r

    supported_ciphers = []

    try:
        for suite in result.scan_result.tls_1_3_cipher_suites.result.accepted_cipher_suites:
            supported_ciphers.append(suite.cipher_suite.name)
    except:
        pass

    return {
        "basic": {
            "protocol": basic["protocol"],
            "cipher": basic["cipher"],
            "certificate": basic["certificate_pem"]  # IMPORTANT
        },
        "full_scan": {
            "supported_ciphers": supported_ciphers
        }
    }