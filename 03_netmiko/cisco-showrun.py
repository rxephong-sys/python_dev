from netmiko import ConnectHandler

cisco_device = {
    'device_type': 'cisco_ios',
    'host': 'YOUR_DEVICE_IP',
    'username': 'YOUR_USERNAME',
    'password': 'YOUR_PASSWORD',
    'secret': 'YOUR_ENABLE_PASSWORD',  # Optional, if enable mode is required
}

net_connect = ConnectHandler(**cisco_device)
net_connect.enable()  # Enter enable mode if needed
output = net_connect.send_command('show running-config')
print(output)
net_connect.disconnect()