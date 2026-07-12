# 📸 App Store Screenshot Maker Skill

Hey there! 👋 Welcome to the **App Store Screenshot Maker** skill.

Ever built an awesome app but dreaded the process of making those beautiful, eye-catching App Store and Google Play screenshots? Me too. That's why this tool exists.

This is a fully automated, research-backed skill designed for Claude/Antigravity that takes your raw screenshots and turns them into stunning, high-converting marketing assets.

### How is this different from a normal template?
**It doesn't use templates.** When you run this skill, Claude acts as a world-class front-end designer. It extracts your brand colors and then dynamically writes a **bespoke, completely custom React/HTML Studio application** tailored specifically to the vibe of your app. 

It does this by:
1. Scanning your raw screenshots to extract a matching brand color palette.
2. Saving your images locally so it doesn't overload its memory context.
3. Dynamically coding a mind-blowing, zero-dependency HTML canvas leveraging Tailwind CSS, React, and 3D CSS transforms.
4. Automatically writing conversion-focused copy (captions) for your screens.
5. Providing an export button that uses `html2canvas` to bundle your final assets into a `.zip` file.

No complex setups, no sign-ups, and absolutely no boring templates. Just raw images in, beautiful mockups out!

---

## 🚀 How to use this with your AI (Example Prompts)

Once the skill is installed, simply point the agent to a folder of your raw app screenshots. Here are a few ways you can trigger it:

**Example 1: The Quick Start**
> "Hey! Can you use the screenshot maker skill on the `test_screenshots` folder? The app is called 'FitTrack' and it's a minimal workout tracker."

**Example 2: Specific Marketing Focus & Vibe**
> "I need to make App Store screenshots. My raw images are in `./my_app_screens/`. The app is a meditation guide called 'ZenFlow'. Please focus the captions on 'reducing anxiety' and 'improving sleep'. When you code the HTML UI, give it a floating, airy vibe with a lot of glassmorphism and smooth background gradients."

**Example 3: Radical Custom Styling**
> "Run the screenshot-maker on `./assets/screenshots`. The app is 'CryptoTracker'. It's a finance app, so make the copy sound professional and trustworthy. I want the generated design to look like a 90s retro arcade! Go crazy with the CSS."

---

## 🛠️ Behind the Scenes (For Developers)

If you want to see how the data extraction works before Claude codes the HTML, you can run the extraction script manually:

```bash
python3 scripts/prepare_assets.py <path_to_screenshots>
```

This generates an `assets_data.js` file containing your extracted color palette and base64 encoded images, which Claude then hooks into its custom-generated HTML.

*(Note: The old `build_studio.py` templating system has been completely deprecated in favor of true AI generative UI!)*

---

*Built with ❤️ to make app marketing less painful and way more beautiful.*
