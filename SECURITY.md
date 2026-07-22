# Security policy

This repository is intended for laboratory and educational use.

Do not commit any of the following:

- private AWS `.pem` keys;
- AWS access keys, secret keys, or session tokens;
- real UERANSIM `key`, `OP`, or `OPC` values;
- `.env` files;
- private network plans that should not be public;
- personal email addresses or AWS account IDs;
- screenshots containing confidential information.

The AWS public IP address preserved in the original benchmark script belonged to a terminated laboratory instance and is no longer active. For a new experiment, update the address locally instead of committing temporary credentials or sensitive values.

## Reporting a vulnerability

Please open a GitHub issue only for non-sensitive security concerns. Do not publish credentials, private keys, or exploit details in a public issue.
