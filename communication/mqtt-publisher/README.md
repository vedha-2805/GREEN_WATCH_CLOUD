# Firebase Service Account Credentials

This directory should contain your Firebase service account credentials file.

## Setup Instructions:
1. Go to Firebase Console (https://console.firebase.google.com/)
2. Select your project
3. Go to Project Settings > Service Accounts
4. Click "Generate new private key"
5. Save the JSON file in this directory
6. Update your code to reference the correct filename

## Security Note:
Never commit actual credential files to git. Add them to .gitignore instead.

## File naming convention:
- Use a descriptive name like: `firebase-service-account.json`
- Or: `green-watch-firebase-credentials.json`
