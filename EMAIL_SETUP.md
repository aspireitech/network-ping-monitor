# 📧 Email Report Setup Guide

## Quick Setup for Gmail

### Step 1: Enable 2-Factor Authentication
1. Go to https://myaccount.google.com/security
2. Enable 2-Step Verification
3. Complete the setup process

### Step 2: Create App Password
1. Visit https://myaccount.google.com/apppasswords
2. Select app: "Mail"
3. Select device: "Windows Computer" (or your OS)
4. Click "Generate"
5. Copy the 16-character password (remove spaces)

### Step 3: Configure in Ping Monitor
1. Click **"⚙️ Email Settings"** button
2. Fill in the form:
   ```
   SMTP Server: smtp.gmail.com
   SMTP Port: 587
   Sender Email: your-email@gmail.com
   Email Password: [paste the 16-char app password]
   Recipient Emails: 
     admin@company.com
     ops@company.com
   ```
3. Click **"Send Test Email"**
4. Check your inbox
5. Click **"Save Configuration"**

### Step 4: Send Reports
- Click **"📧 Send Email Report"** anytime
- Report includes:
  - Current time
  - Total servers, Up count, Down count
  - List of offline servers with downtime
  - List of online servers with response times
  - Beautiful color-coded HTML format

## Other Email Providers

### Outlook/Office 365
```
SMTP Server: smtp.office365.com
SMTP Port: 587
Sender Email: your-email@outlook.com
Password: Your Outlook password
```

### Yahoo Mail
```
SMTP Server: smtp.mail.yahoo.com
SMTP Port: 587
Sender Email: your-email@yahoo.com
Password: App password (generate at Yahoo Account Security)
```

### Custom SMTP Server
```
SMTP Server: mail.yourdomain.com
SMTP Port: 587 (or 465 for SSL)
Sender Email: monitoring@yourdomain.com
Password: Your email password
```

## Email Report Features

### Report Contains:
✅ Header with current date/time
✅ Summary statistics (Total, Up, Down with percentages)
✅ **Offline Servers Section** (highlighted in red)
  - Server name
  - IP/Hostname
  - Downtime duration
✅ **Online Servers Section** (highlighted in green)
  - Server name
  - IP/Hostname
  - Response time (color-coded: green < 50ms, yellow < 150ms, red > 150ms)
✅ Professional HTML formatting
✅ Mobile-responsive design

### Example Report Preview
```
╔══════════════════════════════════════╗
║  Network Ping Monitor Report        ║
║  2026-01-18 14:30:00                ║
╠══════════════════════════════════════╣
║  Total: 50  │  Up: 47  │  Down: 3  ║
╠══════════════════════════════════════╣
║  ⚠️  Offline Servers (3)            ║
║  • Web Server 1 (192.168.1.10)     ║
║    Downtime: 15m 23s                ║
║  • Database (10.0.0.50)            ║
║    Downtime: 2h 45m                 ║
╠══════════════════════════════════════╣
║  ✅ Online Servers (47)             ║
║  • Google DNS (8.8.8.8) - 12ms     ║
║  • Firewall (192.168.1.1) - 2ms    ║
║  ...                                ║
╚══════════════════════════════════════╝
```

## Troubleshooting

### "Authentication failed"
- Verify you're using App Password (not regular password)
- Check 2FA is enabled
- Regenerate app password

### "Connection refused"
- Check SMTP server and port
- Verify firewall allows outbound on port 587
- Try port 465 with SSL

### "Recipient not found"
- Verify email addresses are correct
- Check for typos
- Remove extra spaces

### "Email not received"
- Check spam/junk folder
- Verify recipient email is correct
- Send test email first
- Check email provider limits

## Best Practices

1. **Use dedicated monitoring email**
   - Create monitoring@yourdomain.com
   - Easier to manage and filter

2. **Set up email filters**
   - Create folder for monitoring reports
   - Auto-label as "Network Reports"
   - Keep inbox clean

3. **Test before production**
   - Always send test email first
   - Verify formatting looks good
   - Check all recipients receive it

4. **Schedule regular reports**
   - Morning summary (8 AM)
   - End of day summary (6 PM)
   - Weekly uptime report (Monday)

5. **Security**
   - Never share app passwords
   - Rotate passwords periodically
   - Use separate account for monitoring

## Future Enhancements

Coming soon:
- 📅 Scheduled automatic reports
- 📊 Include performance graphs
- 📱 SMS alerts via Twilio
- 💬 Slack/Teams integration
- 🔔 Alert rules (only send if servers down)
- 📈 Weekly/Monthly summary reports
- 📎 Attach CSV export
- 🎨 Customizable email templates

## Need Help?

- Check [README.md](README.md) for general setup
- See [FEATURES_ROADMAP.md](FEATURES_ROADMAP.md) for planned features
- Open an issue on GitHub
- Check Gmail App Password guide: https://support.google.com/accounts/answer/185833
