# LEDSpicer Profile Creator

This is a command line script written in Python that creates "profile" .xml files that work with the incredible [LEDSpicer](https://github.com/meduzapat/LEDSpicer) project by meduzapat and contributors.

The script was created in mind with RetroPie, and for that reason uses Python 2.7.16. If you're using a later version, small changes to the code will be needed.

## Usage

The script requires that a valid ledspicer.conf file exists with at least one device with elements. Optionally, the script has validation for color presets defined in basicColors.xml if found.

Upon running the script, the general flow is as follows:
1. Define the profile name (or rom name if using game presets)
2. Set the background color
3. Set device element colors
4. Set group colors
5. Set the emulator (or leave blank otherwise)
6. Generate the .xml file

There are preset paths for config file and the ledspicer directory. If your system varies, these variables will need to be updated in the script.

This script can be ran when EmulationStation is closed, or while connected via an SSH session.

## About This Script

I created this script as a way to create profiles for use with the Ultimarc Ultimate IO and the RGB goldleaf buttons. It is ideal for games with a fixed setup, though LEDSpicer does support further customization and animations. I could later on add extra options to include transition and animation support if requested, but for my setup I preferred sticking to always on elements.