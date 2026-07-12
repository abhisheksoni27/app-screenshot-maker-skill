---
name: screenshot-maker
description: Generate gorgeous, completely custom App Store and Google Play screenshots by analyzing brand color palettes from raw images, generating tailored copywriting, and dynamically coding a bespoke React/HTML canvas. Use when asked to create visual marketing assets, design App Store screenshots, wrap screenshots in device frames, or build custom app store presentation assets.
---

# Screenshot Maker Skill

This skill empowers you (the AI) to act as a world-class visual designer and front-end engineer. Instead of relying on hardcoded templates, you will dynamically generate a bespoke, game-changing HTML/React Studio for the user based on their specific app's vibe.

## Core Workflow

### 1. Gather Context & Target Tone
Ask the user (if not provided):
*   **App Name** and **Core Vibe** (e.g. minimalist fitness, 90s retro arcade, neon crypto dashboard).
*   The folder path to their raw screenshots.

### 2. Extract Data & Device Frames
You must extract the brand colors and prepare the images, but feeding massive base64 strings into your own context window will cause you to crash or hallucinate. 

Run this utility script:
```bash
python3 /Users/abhisheksoni/.gemini/skills/screenshot-maker/scripts/prepare_assets.py <screenshots_folder_path>
```
*This script will analyze the colors and safely package all the massive base64 image strings (including a premium transparent device frame mockup, if available) into a local file called `assets_data.js` inside the target folder.*

### 3. Architect the Custom HTML 
Using the color palette returned by the script, **write a custom `studio.html` file** in the screenshots directory. 
*   **DO NOT use pre-made templates**. Code a mind-blowing, custom React UI using Tailwind CSS via CDN.
*   Import the images by placing `<script src="./assets_data.js"></script>` in your `<head>`.
*   Access the user's images via `ASSETS_DATA.images[i].src`.
*   **Crucial Design Step**: If `ASSETS_DATA.device_frame` exists, use it! Set it as a high z-index transparent overlay (using `position: absolute` or similar) directly on top of the user's raw screenshot to give it a photorealistic phone border. 

### 4. Required Technical Features in your HTML
*   Include React, ReactDOM, Babel, and Tailwind via CDN.
*   Include `html2canvas` and `jszip` via CDN.
*   Build an **Export Button** that iterates through the generated mockups, runs `html2canvas` on them, and packages them into a `.zip` file for the user to download.
*   Temporarily remove any CSS `transform` (like 3D tilts) right before calling `html2canvas`, then reapply them, as html2canvas cannot render 3D CSS transforms accurately.

### 5. Design Philosophy (Make it F***ing Awesome)
*   You are a master designer. Depending on the user's app, generate radical UI layouts. 
*   Use `transform: perspective(1000px) rotateY(...)` to create 3D floating phone frames.
*   Use radial gradients, glassmorphism (`backdrop-filter: blur()`), and layered shadows to make the screenshots feel expensive and premium.
*   Write active, punchy marketing copy for the headings (e.g., "Build Wealth.", "Track Instantly."). 
*   Use premium Google Fonts (e.g., Syne, Outfit, Playfair Display) imported via Google Fonts CDN.

### 6. Deliver
Save the file and inform the user they can simply open `studio.html` in their browser to view and download their custom-generated app store screenshots!
