import speedtest

def run_speed_test():
    print("Running speed test...")
    st = speedtest.Speedtest(secure=True)
    st.get_best_server()

    print("Testing Download speed...")
    download_speed = st.download() / 1_000_000

    print("Testing Upload speed...")
    upload_speed = st.upload() / 1_000_000

    ping = st.results.ping

    print("\n ---Results---")
    print(f"Download Speed: {download_speed:.2f} Mbps")
    print(f"Upload Speed: {upload_speed:.2f} Mbps")
    print(f"Ping: {ping} ms")

if __name__ == "__main__":
    run_speed_test()
        