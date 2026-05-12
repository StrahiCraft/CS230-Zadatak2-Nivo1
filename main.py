import os
import threading
import requests

#1. Napisati program koji predstavlja jednostavan preuzimač datoteka koji paralelno
# preuzima više fajlova sa različitih URL-ova koristeći višenitni rad (multithreading).
# Svaka nit (thread) treba da obradi preuzimanje jedne datoteke.


def main():
    urls = [
        "https://github.com/StrahiCraft/CS230-Zadatak1-Nivo1/archive/refs/heads/master.zip",
        "https://en.wikipedia.org/wiki/File:Vergilius_Vaticanus_(Vat._lat._3225),_fol_52r_-_wm_removed.jpg",
        "https://en.wikipedia.org/wiki/File:Sepoltura_di_Miseno.jpg"
    ]
    save_folder = r"./downloads"
    os.makedirs(save_folder, exist_ok=True)

    for url in urls:
        thread = threading.Thread(target=download_from_url(url, save_folder), name="Downloading from: " + url)
        thread.start()


def download_from_url(url, save_folder):
    try:
        response = requests.get(url)

        if response.status_code == 200:
            with open(save_folder, 'wb') as file:
                file.write(response.content)
            print("Successfully downloading from " + url)
        else:
            print(f"Failed to download file, status code: {response.status_code}.")
    except Exception as e:
        print(f"Error: {e}")

    print("\nDownload from: " + url + "complete!\n")


if __name__ == '__main__':
    main()
