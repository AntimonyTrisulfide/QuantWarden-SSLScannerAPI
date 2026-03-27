import ssl, socket
from cryptography import x509
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization


def get_basic_tls(domain, port=443):
    context = ssl.create_default_context()

    conn = context.wrap_socket(
        socket.socket(),
        server_hostname=domain
    )
    conn.connect((domain, port))

    cert_bin = conn.getpeercert(binary_form=True)
    cert = x509.load_der_x509_certificate(cert_bin, default_backend())

    # ✅ FIXED HERE
    cert_pem = cert.public_bytes(
        encoding=serialization.Encoding.PEM
    ).decode()

    data = {
        "protocol": conn.version(),
        "cipher": conn.cipher(),
        "certificate_pem": cert_pem
    }

    conn.close()
    return data