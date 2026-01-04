# Code created by "itsRetro"
# Version created for use with Python version 2.7.16 or earlier
# Feel free to alter or redistribute code as needed

# Call this script from the command line using 'sudo python LEDSpicer_profile_creator.py'

import re

print("--LEDSpicer Profile Creator - Tool created by itsRetro--")
print("")

#
# globals
#

#change these if your system uses different paths
config_path = "/etc/ledspicer.conf"
spicer_dir = "/usr/share/ledspicer/"
colors_file_path = spicer_dir + "basicColors.xml"

devices = {}
groups = []
colors = []

current_device = ""
is_device = False
color_validation = True

#
# functions
#

def validate_color(color, colors):
    if color in colors:
        return True
    else:
        print("ERROR: The typed option is not a valid color. Please try again.")
        print("")
        return False

#
# read and extract elements and groups from ledspicer.conf
#

try:
    with open(config_path, 'r') as reader:
        conf_lines = reader.readlines()

    for line in conf_lines:
        if re.search('<device ', line):
            start = line.find('name=')
            end = line.find("\"", start + 6)

            is_device = True
            current_device = line[start + 6:end]
            devices[current_device] = []

        if re.search('<group', line):
            start = line.find('name=')
            end = line.find("\"", start + 6)

            is_device = False
            current_group = line[start + 6:end]
            groups.append(current_group)

        if re.search('<element ', line) and is_device:
            start = line.find('name=')
            end = line.find("\"", start + 6)

            found_element = line[start + 6:end]
            devices[current_device].append(found_element)

except IOError:
    print("ERROR: Failed to find 'ledspicer.conf'")
    exit(-1)

if len(devices.keys()) < 0:
    print("ERROR: Failed to find a device with elements")
    exit(-1)

for item in devices.keys():
    print("Got device \"" + item + "\" with the following elements:")
    print(str.join(', ', [element for element in devices[item]]))
    print("")

if len(groups) > 0:
    print("Got the following groups:")
    print(str.join(', ', [group for group in groups]))
else:
    print("No groups were detected...")

print("")

#
# attempt load of basicColors.xml for color validation
#

try:
    with open(colors_file_path, 'r') as reader:
        color_lines = reader.readlines()

    for line in color_lines:
        if re.search('<color name=', line):
            start = line.find('name=')
            end = line.find("\"", start + 6)

            found_color = line[start + 6: end]
            colors.append(found_color)

    print("Read the colors file and retrieved " + len(colors).__str__() + " presets: ")
    print(str.join(", ", [item for item in colors]))
    print("")

except IOError:
    print("NOTICE: Failed to find the color file. Color validation will be disabled!")
    print("")
    color_validation = False

#
# file name and background color user input
#

fileout_name = raw_input("Choose a rom name to write: ")

print("")

while True:
    background_color = raw_input("Choose a background color: ")

    if color_validation:
        if validate_color(background_color, colors):
            break
    else:
        break

output_list = []
output_list.append("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n")
output_list.append("<LEDSpicer version=\"1.0\" type=\"Profile\" backgroundColor=\"{}\">\n".format(background_color))

print("")

#
# elements user input
#

set_elements = raw_input("Do you want to set alwaysOnElements? (Y/N): ")
print("")

if set_elements.upper() == "Y":
    output_list.append("<alwaysOnElements>\n")

    for elements in devices.values():
        for element in elements:
            while True:
                option = raw_input("Choose a color to assign to element \"" + element + "\" (or 's' to skip): ")
  
                if option != 's':
                    if color_validation:
                        if validate_color(option, colors):
                            output_list.append("<element name=\"{}\" color=\"{}\" />\n".format(element, option))
                            break
                    else:
                        output_list.append("<element name=\"{}\" color=\"{}\" />\n".format(element, option))
                        break      
                else:
                    print("Skipped...")
                    print("")
                    break

    output_list.append("</alwaysOnElements>\n")

#
# groups user input
#

if len(groups) > 0:
    set_groups = raw_input("Do you want to set alwaysOnGroups? (Y/N): ")
    print("")

    if set_groups.upper() == "Y":
        output_list.append("<alwaysOnGroups>\n")

        for group in groups:
            while True:
                option = raw_input("Choose a color to assign to group \"" + group + "\" (or 's' to skip): ")
                if option != 's':
                    if color_validation:
                        if validate_color(option, colors):
                            output_list.append("<group name=\"{}\" color=\"{}\" />\n".format(group, option))
                            break
                    else:
                        output_list.append("<group name=\"{}\" color=\"{}\" />\n".format(group, option))
                        break
                else:
                    print("Skipped...")
                    print("")
                    break

        output_list.append("</alwaysOnGroups>\n")

output_list.append("</LEDSpicer>")

#
# write to file
#

if len(output_list) < 6:
    print("ERROR: There are not enough elements or groups to create a valid profile")
    exit(-1)

dest_system = raw_input("What is the system? (make sure the directory exists first!): ")

if len(dest_system) == 0:
    dest_system = ""
else:
    dest_system += "/"

destination = spicer_dir + "profiles/" + dest_system + fileout_name + '.xml'

try:
    with open(destination, 'w') as writer:
        writer.writelines(output_list)
        print("Successfully created profile: " + fileout_name + ".xml")
except IOError:
    print("ERROR: Could not create the file in the specified destination: " + destination)