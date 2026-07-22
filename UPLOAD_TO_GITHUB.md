# Uploading the repository to GitHub

After extracting the archive, open a terminal in the `5g-mec-edge-cloud-testbed` directory.

```bash
git init
git branch -M main
git add .
git commit -m "Initial 5G MEC edge-cloud testbed"
git remote add origin <GITHUB_REPOSITORY_URL>
git push -u origin main
```

Before pushing, check for sensitive material:

```bash
git status
git grep -nE 'BEGIN .*PRIVATE KEY|aws_secret_access_key|aws_access_key_id'
```

Do not place real credentials in `ns-ue.example.yaml`, and do not commit a local `ns-ue.local.yaml` file.
