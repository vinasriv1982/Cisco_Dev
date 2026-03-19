from helper import *
import sys
import yaml
import json
import xml.dom.minidom as minidom
import xml.etree.ElementTree as ET
import xmltodict

if __name__ == "__main__":
        #########################################
    #              Procedure 1              #
    #########################################
    # Add print statement here
    print("DevNet")

    #########################################
    #              Procedure 2              #
    #########################################
    print('##################')
    print('###### YAML ######')
    print('##################')

    # Open the user.yaml file as read only
    with open('user.yaml', 'r') as file:
        user_yaml_content = file.read()
        user_yaml = yaml.safe_load(user_yaml_content)

    # print("user.yaml contents (raw):\n" + user_yaml_content + "\nParsed YAML object:\n" + str(user_yaml))
    print("Type of user_yaml variable:")
    print(type(user_yaml))
    
    print('----------------------')

    # Iterate over the keys of the user_yaml and print them
    print('Keys in user_yaml:')
    for key in user_yaml.keys():
        print(key)
    print('----------------------')

    # Create a new instance of class User
    user = User()
    user.id = user_yaml['id']
    user.first_name = user_yaml['first_name']
    user.last_name = user_yaml['last_name']
    user.birth_date = user_yaml['birth_date']
    user.address = user_yaml['address']
    user.score = user_yaml['score']
    print("User object:")
    print(user)
    
        #########################################
    #              Procedure 3              #
    #########################################
    print('##################')
    print('###### JSON ######')
    print('##################')
        # Create JSON structure from the user object
    user_json = json.dumps(user, default=serializeUser, indent=4)
    print("User JSON object:")
        # Create JSON structre with indents and soreted keys
    print('JSON with indents and sorted keys')
    print(user_json)
    #########################################
    #              Procedure 4              #
    #########################################
    print('######################')
    print('# XML - Element Tree #')
    print('######################')
      # Parse the user.xml file
    tree = ET.parse('user.xml')
    root = tree.getroot()
    # Print the tags
    print('Tags in user.xml:')
    for element in root:
        print(element.tag)
    print('----------------------')
        # Print the value of id tag
    print('id tag value:')
    print(root.find('id').text)
    print('----------------------')
    # Print the value of first_name tag
    print('first_name tag value:')
    print(root.find('first_name').text)
    print('----------------------')
    # Print the value of last_name tag
    print('last_name tag value:')
    print(root.find('last_name').text)
    print('----------------------')
    # Print the value of birth_date tag 
        # Find all elements with the tag address in root
    addresses =  root.findall('address')

    # Print the adresses in the xml
    print('Addresses:')
    for address in addresses:
        for i in address.iter():   
            print(i.tag + ':' + i.text)

    print('----------------------')
    print('Print the structure')    
    for k in root.iter():   
        print(k.tag + ':' + k.text)