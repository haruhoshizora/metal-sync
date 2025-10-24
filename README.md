# Tidal Scraper (Arch Linux)

A simple Selenium-based script that automates music downloads from https://tidal.squid.wtf.
It reads names from a file called metal.txt and automatically searches and downloads each one.

## Requirements

- Arch Linux
- google-chrome-stable installed
- Internet connection
- Basic terminal knowledge

## Setup Instructions

1. Install Git:
```
sudo pacman -S git
```

2. Install Python and Pip:
```
sudo pacman -S python python-pip
```

3. Install Yay (if not installed):
```
git clone https://aur.archlinux.org/yay.git
cd yay
makepkg -si
```

4. Install ChromeDriver using Yay:
```
yay -S chromedriver
```

## Verify Versions Match

Make sure Google Chrome and ChromeDriver versions match.

Check both:
```
google-chrome-stable --version
chromedriver --version
```

If they do not match (for example, Chrome 129 vs ChromeDriver 128), update one of them so both have the same major version.

## Setup Python Virtual Environment

It is recommended to use a virtual environment.

1. Create a virtual environment in your home directory:
```
python -m venv ~/venv
```

2. Activate it:
```
source ~/venv/bin/activate
```

3. Install required dependencies:
```
pip install selenium
```

## Run the Script

1. Clone this repository:
```
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```

2. Make sure a file named metal.txt exists in the same folder as the script.
Each line should contain one search term (for example, a band name or album).

3. Run the script:
```
python tidal_scraper.py
```

## Output

- All downloaded files will be saved in ~/metal.
- If the folder does not exist, the script will create it automatically.

## Notes

- The script uses Google Chrome in normal (non-headless) mode.
- For educational and personal automation use only.
- Works best on a clean Arch Linux setup with updated packages.
