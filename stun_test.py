import stun

def main():
    nat_type, external_ip, external_port = stun.get_ip_info(
        stun_host='stun.l.google.com',
        stun_port=19302
    )

    print("NAT Type       :", nat_type)
    print("External IP    :", external_ip)
    print("External Port  :", external_port)

if __name__ == "__main__":
    main()
