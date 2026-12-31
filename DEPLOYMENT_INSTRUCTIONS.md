# Knox Demand Website - Deployment Instructions

## What was created locally

All files are ready in `/c/Users/Nathans first comput/knox`:

```
content/index.html          - Landing page ($5,000 BP offer)
css/style.css               - High-contrast design styles  
js/main.js                  - FAQ accordion & interactions
package.json                - Node/Railway deployment config
server.js                   - Static file server for Railway
```

## Problem: GitHub SSH authentication not configured

The git push is failing because your SSH key isn't properly set up on GitHub.

## Solution 1: Configure SSH Key (Recommended)

### Step 1: Generate or use existing SSH key
Check if you already have an SSH key:
```bash
ls ~/.ssh/id_rsa*
cat ~/.ssh/id_rsa.pub
```

If you don't have one, generate it on your Windows machine:
```powershell
ssh-keygen -t ed25519 -C "nate-softwhere@aluminary.com" -f ~/.ssh/knox-demand
```

### Step 2: Add to GitHub
Go to https://github.com/settings/keys
Click "New SSH key"
Paste the content of your public key (from `cat ~/.ssh/id_rsa.pub`)
Name it something like "knox-demand-deploy"

### Step 3: Force push again
```bash
cd /c/Users/Nathans first comput/knox
git push -u origin main --force
```

## Solution 2: Use Personal Access Token (Alternative)

If SSH doesn't work, use a GitHub Personal Access Token:

1. Generate PAT at https://github.com/settings/tokens
   - Select "classic" token type
   - Check "repo" scope
   - Generate token

2. Add as git credential helper:
```bash
git config --global credential.helper store
git credential-cache -h  # Get the cache location
```

3. Then push:
```bash
# Enter username: aluminary
# Enter password: YOUR_PERSONAL_ACCESS_TOKEN_HERE
git push -u origin main --force
```

## Solution 3: Manual File Upload via GitHub Web UI

1. Go to https://github.com/Aluminary/knox-demand
2. Navigate to the `content` folder (create if needed)
3. Click "Create new file" for:
   - content/index.html (21KB)
   - css/style.css (10KB)
   - js/main.js (3.4KB)
   - package.json
   - server.js

## Solution 4: Deploy Directly via Railway CLI

If you can push to GitHub, deploy directly:

```bash
cd /c/Users/Nathans first comput/knox
railway up --deploy-from-branch main
```

Railway will automatically detect the Express/Node app and build it.

## What changed in this commit

- **$5,000 upfront trial pricing** (14 days)
- **Q2 performance review model** - Results determine if owner approves next project
- **Owner approval at each step** - Changes require customer sign-off before implementation  
- **8 bonus tools** clearly explained with strong names and value propositions
- **Hormozi-style positioning** - No discounting, simple & readable copy
- **High-contrast design** - Easy to read, minimal competing colors
- **Clean HTML/CSS/JS** - Single landing page structure

## Next Steps After Successful Push

1. Railway will auto-deploy from the commit
2. Visit https://[your-railway-app-url].railway.app
3. Configure domain: knoxdemand.com
4. Verify DNS records point to Railway app
