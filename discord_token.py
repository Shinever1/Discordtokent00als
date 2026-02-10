import requests
import time

token = input("Enter discord token: ").strip()
headers = {'Authorization': token}

print("Checking token")
try:
    r = requests.get('https://discord.com/api/v9/users/@me', headers=headers)
    if r.status_code == 200:
        print("Token is valid")
        user_info = r.json()
        
        while True:
            user_choices = ["(1) Mass dm",
                            "(2) Check info",
                            "(3) DM one user",
                            "(4) Delete all friends",
                            "(5) Delete one friend",
                            "(6) Leave all servers",
                            "(7) Exit"]
            
            print("\n" + "="*40)
            print("\n".join(user_choices))
            choice = input("\nEnter your choice: ").strip()
            
            if choice == "1":
                print("\nEnter message to mass dm")
                message = input("Message: ").strip()
                
               
                dm_response = requests.get('https://discord.com/api/v9/users/@me/channels', headers=headers)
                if dm_response.status_code == 200:
                    dm_channels = dm_response.json()
                    user_ids = []
                    for channel in dm_channels:
                        if 'recipients' in channel and channel['recipients']:
                            for recipient in channel['recipients']:
                                if recipient['id'] != user_info['id']: 
                                    user_ids.append(recipient['id'])
                    
                    if not user_ids:
                        print("No users found in DMs!")
                        continue
                    
                    print(f"Found {len(user_ids)} users in DMs")
                    success = 0
                    for user_id in user_ids:
                        dm_payload = {"recipients": [user_id]}
                        dm_resp = requests.post('https://discord.com/api/v9/users/@me/channels', 
                                               headers=headers, json=dm_payload)
                        if dm_resp.status_code == 200:
                            channel_id = dm_resp.json()['id']
                            msg_payload = {"content": message}
                            msg_resp = requests.post(f'https://discord.com/api/v9/channels/{channel_id}/messages',
                                                   headers=headers, json=msg_payload)
                            if msg_resp.status_code == 200:
                                success += 1
                                print(f"Sent to user {user_id}")
                            else:
                                print(f"Failed to send to {user_id}")
                        else:
                            print(f"Failed to create DM for {user_id}")
                        time.sleep(0)
                    print(f"Successfully sent to {success}/{len(user_ids)} users")
                
            elif choice == "2":
                print("\n" + "="*40)
                print("ACCOUNT INFO")
                print("="*40)
                print(f"Username: {user_info['username']}#{user_info['discriminator']}")
                print(f"ID: {user_info['id']}")
                print(f"Email: {user_info.get('email', 'N/A')}")
                print(f"Phone: {user_info.get('phone', 'N/A')}")
                print(f"2FA Enabled: {user_info.get('mfa_enabled', 'N/A')}")
                print(f"Verified: {user_info.get('verified', 'N/A')}")
                
 
                discord_epoch = 1420070400000
                timestamp = ((int(user_info['id']) >> 22) + discord_epoch) / 1000
                created_at = time.strftime('%Y-%m-%d %H:%M:%S', time.gmtime(timestamp))
                print(f"Account created at: {created_at}")
                

                nitro_type = user_info.get('premium_type', 0)
                if nitro_type == 1:
                    print("Nitro: Classic")
                elif nitro_type == 2:
                    print("Nitro: Full")
                else:
                    print("Nitro: No")
                
  
                friends_resp = requests.get('https://discord.com/api/v9/users/@me/relationships', headers=headers)
                if friends_resp.status_code == 200:
                    friends = friends_resp.json()
                    print(f"Friends: {len(friends)}")
                
       
                guilds_resp = requests.get('https://discord.com/api/v9/users/@me/guilds', headers=headers)
                if guilds_resp.status_code == 200:
                    guilds = guilds_resp.json()
                    print(f"Servers: {len(guilds)}")
            
            elif choice == "3":
                print("\nDM one user")
                user_id = input("Enter the user ID to DM: ").strip()
                message = input("Enter the message to send: ").strip()
                dm_payload = {"recipients": [user_id]}
                dm_response = requests.post('https://discord.com/api/v9/users/@me/channels', 
                                          headers=headers, json=dm_payload)
                
                if dm_response.status_code == 200:
                    channel_id = dm_response.json()['id']
                    message_payload = {"content": message}
                    
          
                    send_response = requests.post(f'https://discord.com/api/v9/channels/{channel_id}/messages',
                                                headers=headers, json=message_payload)
                    
                    if send_response.status_code == 200:
                        print("Message sent successfully")
                    else:
                        print(f"Failed to send message: {send_response.status_code}")
                else:
                    print(f"Failed to create DM: {dm_response.status_code}")
            
            elif choice == "4":
                print("\nDeleting all friends")
                
                
              
       
                friends_resp = requests.get('https://discord.com/api/v9/users/@me/relationships', headers=headers)
                if friends_resp.status_code == 200:
                    friends = friends_resp.json()
                    print(f"Found {len(friends)} friends")
                    
                    deleted = 0
                    for friend in friends:
                        user_id = friend['user']['id']
                   
                        delete_resp = requests.delete(f'https://discord.com/api/v9/users/@me/relationships/{user_id}',
                                                    headers=headers)
                        
                        if delete_resp.status_code == 204:
                            deleted += 1
                            print(f"Deleted {friend['user']['username']}")
                        else:
                            print(f"Failed to delete {friend['user']['username']}")
                        
                        time.sleep(0)  
                    
                    print(f"Deleted {deleted}/{len(friends)} friends")
                else:
                    print("Failed to get friends list")
            
            elif choice == "5":
                print("\nDelete one friend")
                friends_resp = requests.get('https://discord.com/api/v9/users/@me/relationships', headers=headers)
                if friends_resp.status_code == 200:
                    friends = friends_resp.json()
                    
                    if not friends:
                        print("You have no friends!")
                        continue
                    
                    print("Your friends:")
                    for i, friend in enumerate(friends, 1):
                        print(f"{i}. {friend['user']['username']}#{friend['user']['discriminator']}")
                    
                    try:
                        friend_num = int(input("\nEnter friend number to delete: ").strip())
                        if 1 <= friend_num <= len(friends):
                            friend = friends[friend_num - 1]
                            user_id = friend['user']['id']
                            delete_resp = requests.delete(f'https://discord.com/api/v9/users/@me/relationships/{user_id}',
                                                        headers=headers)
                            if delete_resp.status_code == 204:
                                print("Friend deleted successfully!")
                            else:
                                print("Failed to delete friend")
                        else:
                            print("Invalid number!")
                    except:
                        print("Invalid input!")
                else:
                    print("Failed to get friends list")
            
            elif choice == "6":
                print("\nLeaving all servers")
                
                
                
                guilds_resp = requests.get('https://discord.com/api/v9/users/@me/guilds', headers=headers)
                if guilds_resp.status_code == 200:
                    guilds = guilds_resp.json()
                    print(f"Found {len(guilds)} servers")
                    
                    left = 0
                    for guild in guilds:
                        guild_id = guild['id']
                        leave_resp = requests.delete(f'https://discord.com/api/v9/users/@me/guilds/{guild_id}',
                                                   headers=headers)
                        
                        if leave_resp.status_code == 204:
                            left += 1
                            print(f"Left {guild['name']}")
                        else:
                            print(f"Failed to leave {guild['name']}")
                        
                        time.sleep(0)  
                    
                    print(f"Left {left}/{len(guilds)} servers")
                else:
                    print("Failed to get servers list")
               
            
            elif choice == "7":
                print("Exiting...")
                break
            
            else:
                print("Invalid choice")
                

    
    else:
        print("Token is invalid")
        
except Exception as e:
    print(f"An error occurred: {e}")