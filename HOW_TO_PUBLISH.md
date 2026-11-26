# How to turn this folder into a public GitHub repository

1. **Create the repo on GitHub**  
   New repository → name it e.g. `gkma-fsm-haulage` → Public → do **not** initialise with a README (we already have one).

2. **Push the files**
   ```bash
   cd gkma-fsm-haulage
   git init
   git add .
   git commit -m "Initial commit: GKMA faecal sludge haulage scenarios"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/gkma-fsm-haulage.git
   git push -u origin main
   ```

3. **Add your figures**  
   Copy the PNGs produced by the script (or your own designs) into `results/figures/`.  
   Then edit the root `README.md` to embed the ones you want, e.g.:
   ```markdown
   ![Catchment panel](results/figures/panel_catchment_all.png)
   ```

4. **Optional GitHub Pages site** (looks closer to the procurement-risk example)  
   - Settings → Pages → Source: Deploy from a branch  
   - Branch: `main` / folder: `/docs`  
   - After a minute the site will be at `https://YOUR_USERNAME.github.io/gkma-fsm-haulage/`  
   - Edit `docs/index.md` and add more pages if you want a multi-section site.

5. **Update placeholders**  
   Search-and-replace `[your-username]` and `[Your name / organisation]` in:
   - `README.md`
   - `docs/index.md`
   - `CITATION.cff`

6. **Optional polish**
   - Add a repository description and topics: `kampala`, `faecal-sludge`, `gis`, `openstreetmap`, `sanitation`, `uganda`
   - Pin the repo or add a social preview image
   - Link the original openwashdata package and the 2017 paper in the About section

That’s it. The README is already written as a self-contained landing page that works well both on github.com and on GitHub Pages.
