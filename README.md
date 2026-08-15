# Color Detection Using OpenCV 🎨

Hey everyone! 👋

This is one of my Python Computer Vision projects.

In this project, I used **OpenCV, NumPy, Pandas and CSV** to detect colors using my webcam.

The main idea is simple:

I select a color → the camera starts → the program detects that color → the selected color stays visible → the remaining background becomes grayscale.

## What I Used

- Python 🐍
- OpenCV
- NumPy
- Pandas
- CSV
- HSV Color Space

## How This Project Works

First, the program reads the color information from the CSV file.

The CSV contains:

- Color name
- Lower HSV bound
- Upper HSV bound

Then I select the color I want to detect.

For example:

```text
Enter the color you want to detect: yellow
Then it starts opening the video and detecting the colour you have choosen.
Press 'Q' to quit from the video.
