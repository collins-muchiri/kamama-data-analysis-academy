# Security and data protection

Do not commit:
- GitHub or Kaggle tokens, OAuth secrets, passwords, `.env` files or private keys.
- Participant-level, health, beneficiary, case-management, employee or other personal data.
- Credentials, contact details, home coordinates, unique IDs or unredacted screenshots.
- Dataset copies whose terms do not permit redistribution.

Use synthetic data for exercises involving sensitive domains. For authorised research, follow the data controller's lawful basis, consent, minimisation, retention, access control and de-identification requirements. A public repository is not an appropriate location for confidential microdata.

If a credential is exposed, revoke it immediately, rotate it and inspect recent account activity. Do not rely on deleting the commit alone; the secret may remain in Git history and caches.
