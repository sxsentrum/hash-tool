import hashlib
import pyfiglet
from colorama import init , Fore , Style


# Educational Project
# I am a beginner learning Python and hashing.
# This tool is intended for learning and practice only.
# Do not use it for illegal activities.

def main():
    ascii_art = pyfiglet.figlet_format("Hash tool")
    print(Fore.RED +Style.NORMAL + ascii_art)
    print("Guide in README.md")

    decrypt_version = str(input("CHECK WHICH DECRYPT WE SUPPORT? (Y/N)"))
    if decrypt_version == "Y".upper():
        print(Fore.YELLOW + "We support decrypt (SHA1 , MD5 , SHA256 , SHA224)")
    elif decrypt_version == "N".upper():
        breakpoints


    type_of_hash = str(input("Enter hash type (md5 / sha1) :")).lower()
    file_path = str(input("Enter path to the wordlist file :"))
    targets_hash = str(input(f"Enter hash {type_of_hash} format :"))



    try:
        with(open(file_path , "r")) as file:
            for line in file:
                word = line.strip()

                if type_of_hash == "md5":
                    hash_object = hashlib.md5(word.encode())
                elif type_of_hash == "sha1":
                    hash_object = hashlib.sha1(word.encode())
                elif type_of_hash == "sha256":
                    hash_object = hashlib.sha256(word.encode())
                elif type_of_hash == "sha224":
                    hash_object = hashlib.sha224(word.encode())
                else:
                    print("Unsupported hash type , sorry :")
                    return

                if hash_object.hexdigest() == targets_hash:
                    print(Fore.GREEN + f"Match found! {word}")
                    return
        print(Fore.RED + f"No match found! {word}")
    except FileNotFoundError:
        print(Fore.RED + "Error , please check path to the file..")
    except Exception as error:
        print(Fore.RED + "Error {error}")

if __name__ == "__main__":
    main()