import os
import tempfile
import time
import random
from PIL import Image, UnidentifiedImageError
import pandas as pd
import requests
import urllib.request, urllib.error
from io import BytesIO      # In memory bytes buffer
from pathlib import Path
from colorama import Fore, Style

from image_viewer import convert

def define_path(folder=None):
    repo_root = Path(__file__).resolve().parent
    path = repo_root / 'data' / folder if folder is not None else repo_root
    return path

def image_exists(filename, folder=None):
    path = define_path(folder) / filename
    return path.exists()

def save_image(img, filename="IkoImage.jpg", folder=None):
    output_dir = define_path(folder)
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir / filename

    fd, temp_path = tempfile.mkstemp(dir=output_dir, suffix=file_path.suffix)

    try:
        with os.fdopen(fd, 'wb') as temp_file:
            img_format = file_path.suffix.lstrip('.').upper() or img.format
            if img_format == 'JPG':
                img_format = 'JPEG'

            if img_format == 'JPEG' and img.mode != 'RGB':
                img = img.convert('RGB')
            
            img.save(temp_file, format=img_format)
            temp_file.flush()
            os.fsync(temp_file.fileno())

        os.replace(temp_path, file_path)
    except Exception:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise

def download_all_locally(df, img_url_col_name, folder='IkoNet_Images'):
    img_url_col = df[img_url_col_name]
    length = len(img_url_col)
    skip_delay = False
    failed_images = []
    for index, (img_url, artwork_id) in enumerate(zip(df[img_url_col_name], df["artworkID"])):
        filename = f"{artwork_id}.jpg"

        if image_exists(filename, folder):
            print(Fore.CYAN + f"{index + 1} | {img_url} | Already exists as {filename}" + Style.RESET_ALL)
            continue
   
        for attempt in range(10):
            try:                    
                img = convert(img_url)
                save_image(img, filename, folder)
                print(f"{index + 1} | {img_url} | Successfully saved as {filename}.")
                if (index + 1) == length: skip_delay = True
                break
            except (requests.exceptions.HTTPError, requests.exceptions.Timeout, requests.exceptions.ConnectionError) as e:
                
                response = getattr(e, "response", None)
                status = response.status_code if response is not None else None

                is_retryable = status in (429, 500, 502, 503, 504) or status is None



                if not is_retryable or attempt == 9:
                    reason = f"Status {status}" if status else type(e).__name__
                    print(Fore.RED + f"Failed on image {index + 1} ({filename}) | {reason} | " + Style.RESET_ALL + f"Failed on Attempt: {attempt}")
                    failed_images.append((index + 1, filename, img_url))
                    if (index + 1) == length: skip_delay = True
                    break

                retry_after = e.response.headers.get("Retry-After") if response is not None else None
                if retry_after and retry_after.isdigit():
                    delay = int(retry_after)
                else:
                    delay = min(120, 5 * (2 ** attempt))
                
                delay += random.uniform(0, 1)
                time.sleep(delay)

            except UnidentifiedImageError:
                print(Fore.RED + f"Failed on image {index + 1} ({filename}) | UnidentifiedImageError (not a valid image)" + Style.RESET_ALL)
                failed_images.append((index + 1, filename, img_url))
                if (index + 1) == length:
                    skip_delay = True
                break


        if not(skip_delay): time.sleep(3)
        skip_delay = False

    if failed_images:
        print(Fore.YELLOW + f"\nDownload finished with {len(failed_images)} failed image(s):" + Style.RESET_ALL)
        for img_num, fname, url in failed_images:
            print(Fore.RED + f"  - Image {img_num} ({fname}): {url}" + Style.RESET_ALL)
    else:
        print(Fore.GREEN + "Download Complete!" + Style.RESET_ALL + f" All {length} of your images were successfully downloaded and can be found inside the data\\{folder} directory!")