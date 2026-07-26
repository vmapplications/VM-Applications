# Deploy To-Do List App to GitHub Pages

## Option 1: GitHub Pages (Easiest - Free)

### Step 1: Enable GitHub Pages

1. Go to your GitHub repository
2. Click **Settings**
3. Scroll to **Pages** section
4. Under "Source", select **Branch: todo-app**
5. Select **/ (root)** folder
6. Click **Save**

### Step 2: Access Your App

Your app will be live at:
```
https://vmapplications.github.io/vm-applications/todo-app/
```

**That's it! No configuration needed.**

---

## Option 2: Netlify (Very Easy - Free)

### Step 1: Connect to Netlify

1. Go to [netlify.com](https://netlify.com)
2. Click **Sign up** (use GitHub)
3. Authorize Netlify
4. Click **New site from Git**
5. Choose GitHub
6. Select `vm-applications` repository
7. Choose **todo-app** branch

### Step 2: Configure Build Settings

- **Build command**: (leave empty)
- **Publish directory**: `.`
- **Base directory**: `todo-app`

Click **Deploy site**

### Step 3: Access Your App

Netlify will assign a unique URL like:
```
https://vm-todo-app.netlify.app
```

---

## Option 3: Vercel (Very Easy - Free)

### Step 1: Deploy to Vercel

1. Go to [vercel.com](https://vercel.com)
2. Click **Sign up** (use GitHub)
3. Click **Import Project**
4. Select `vm-applications` repository
5. Set **Root Directory**: `todo-app`
6. Click **Deploy**

### Step 2: Access Your App

Vercel will assign a unique URL:
```
https://vm-todo-app.vercel.app
```

---

## Option 4: Any Static Web Hosting

### Method 1: File Upload

1. Compress the `todo-app` folder
2. Upload to your hosting provider (Bluehost, GoDaddy, etc.)
3. Extract files
4. Access via your domain

### Method 2: FTP Upload

```bash
# Using FTP client
1. Connect to your server
2. Upload files from todo-app folder:
   - index.html
   - styles.css
   - script.js
3. Make files public
```

---

## Option 5: AWS S3 + CloudFront

### Step 1: Create S3 Bucket

```bash
aws s3 mb s3://vm-todo-app --region us-east-1
```

### Step 2: Enable Static Website Hosting

1. Go to S3 bucket
2. Click **Properties**
3. Enable **Static website hosting**
4. Set index document to `index.html`

### Step 3: Upload Files

```bash
aws s3 sync todo-app s3://vm-todo-app/
```

### Step 4: Make Files Public

Bucket policy:
```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::vm-todo-app/*"
    }
  ]
}
```

### Step 5: CloudFront (Optional - for HTTPS)

1. Create CloudFront distribution
2. Set S3 bucket as origin
3. Enable HTTPS
4. Use custom domain

---

## Quick Comparison

| Platform | Cost | Setup | Custom Domain | HTTPS | Notes |
|----------|------|-------|---------------|-------|-------|
| GitHub Pages | Free | 5 min | Yes (paid) | Yes | Built-in |
| Netlify | Free | 5 min | Yes (free) | Yes | Easy CI/CD |
| Vercel | Free | 5 min | Yes (free) | Yes | Fast edge network |
| AWS S3 | Minimal | 10 min | Yes | No* | Scalable |
| Traditional Host | $5-50/mo | 15 min | Yes | Yes | Most flexibility |

*Use CloudFront for HTTPS on S3

---

## Recommended: GitHub Pages (Simplest)

Since your code is already on GitHub:

1. Your repo already has GitHub Pages capability
2. No additional accounts needed
3. Automatic updates with git push
4. Free and reliable
5. Perfect for static apps like to-do list

### Enable GitHub Pages Now

```bash
# 1. Navigate to your repo on GitHub
# 2. Settings → Pages
# 3. Select Branch: todo-app
# 4. Select Folder: / (root)
# 5. Save

# Your app will be at:
# https://vmapplications.github.io/vm-applications/todo-app/
```

---

## Custom Domain Setup (Optional)

### GitHub Pages with Custom Domain

1. Get a domain (GoDaddy, Namecheap, etc.)
2. Update DNS settings:
   - Add CNAME: `vmapplications.github.io`
   - Or use A records: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
3. Add CNAME file to repo root: `CNAME`
4. Content: `yourdomain.com`
5. Commit and push

### Example DNS Configuration

```
Type    | Name | Value
--------|------|------
CNAME   | www  | vmapplications.github.io
A       | @    | 185.199.108.153
A       | @    | 185.199.109.153
A       | @    | 185.199.110.153
A       | @    | 185.199.111.153
```

---

## Automatic Deployment

### With Netlify

```toml
# netlify.toml
[build]
  base = "todo-app"
  publish = "."
```

### With Vercel

```json
// vercel.json
{
  "buildCommand": "",
  "outputDirectory": "todo-app",
  "public": true
}
```

---

## Troubleshooting

### App not loading at correct URL

- Check repository settings → Pages
- Ensure branch and folder are correct
- Clear browser cache (Ctrl+Shift+Del)
- Wait 5-10 minutes for GitHub Pages to rebuild

### Local storage not working

- Verify your domain allows localStorage
- Check browser console for errors
- Try incognito mode
- Ensure JavaScript is enabled

### Files not updating

- Push changes to correct branch
- Wait for deployment to complete (GitHub Pages badge)
- Hard refresh: Ctrl+F5 (or Cmd+Shift+R on Mac)
- Clear browser cache

---

## Go Live Today!

### Quickest Path (5 minutes):

```bash
# 1. Ensure code is pushed to todo-app branch
git push origin todo-app

# 2. Go to GitHub → Settings → Pages
# 3. Select Branch: todo-app
# 4. Select Folder: / (root)
# 5. Save

# 6. Wait 1-2 minutes
# 7. Visit: https://vmapplications.github.io/vm-applications/todo-app/
```

---

**Deployment Status**: Ready to deploy  
**Recommended Platform**: GitHub Pages or Netlify  
**Time to Live**: 5-10 minutes  
**Cost**: FREE

