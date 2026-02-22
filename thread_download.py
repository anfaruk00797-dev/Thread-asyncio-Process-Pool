import threading
import time


def download_file(file_name):
    print(f"กำลังดาวน์โหลด {file_name}...")
    time.sleep(2)
    print(f"{file_name} ดาวน์โหลดเสร็จแล้ว!")


def main():
    files = ["file1", "file2", "file3", "file4", "file5"]
    threads = []

    for file in files:
        t = threading.Thread(target=download_file, args=(file,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()


if __name__ == "__main__":
    main()
