# SSH Log Parser

Hello!

This is a small Python automation project built to analyze SSH authentication logs and make them easier to understand.

It currently focuses on identifying failed SSH login attempts and highlighting the IP addresses responsible for them.

## Who is this for?

It's not restricted to any particular audience!

Anyone interested in understanding their system's security logs can use it. System administrators, aspiring SOC analysts, security enthusiasts, and threat hunters might find it useful as a starting point.

## What does it do?

- Scans SSH authentication logs.
- Identifies failed login attempts.
- Extracts suspicious source IP addresses.
- Summarizes authentication activity.

## What's next?

There is plenty of room for improvement.

The script could be extended to:
- Integrate with Fail2ban.
- Trigger custom firewall rules.
- Detect repeated login attempts.
- Generate automated security reports.
- Identify successful logins following suspicious activity.

## A small reality check

I know this isn't particularly impressive in comparison to what modern SIEM platforms already offer.

Tools like Wazuh, Splunk, and Microsoft Sentinel provide much more sophisticated log analysis, correlation, alerting, and automation.

But that's not really the point.

This is a learning project. I'm using it to understand Linux authentication logs, Python automation, and the fundamentals of security monitoring.

I'm learning, experimenting, making mistakes, and improving along the way.

**Thanks for stopping by. Hope you find something useful here!**
