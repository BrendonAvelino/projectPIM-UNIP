
# Script to create a user entry for the backend users.json file.
# Usage: python create_user.py <username> <full_name>
# It will prompt for password and generate bcrypt hash and TOTP secret.
import sys, json, os, getpass
from passlib.context import CryptContext
import pyotp
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def main():
    if len(sys.argv) < 3:
        print('Usage: python create_user.py <username> <full_name>')
        return
    username = sys.argv[1]
    full_name = sys.argv[2]
    password = getpass.getpass('Password: ')
    role = input('Role (admin/researcher): ') or 'researcher'
    hashed = pwd_context.hash(password)
    totp_secret = pyotp.random_base32()
    user = {
        username: {
            'username': username,
            'full_name': full_name,
            'hashed_password': hashed,
            'role': role,
            'totp_secret': totp_secret
        }
    }
    base = os.path.dirname(os.path.dirname(__file__))
    users_file = os.path.join(base, 'app', 'users.json')
    # Merge if exists
    if os.path.exists(users_file):
        with open(users_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
    else:
        data = {}
    data.update(user)
    with open(users_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)
    print('User created. TOTP secret (store securely):', totp_secret)

if __name__ == '__main__':
    main()
