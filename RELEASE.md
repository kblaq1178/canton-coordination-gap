# Public release checklist

1. Personally review the article, citations, solver, code and figures; complete author disclosures and check the grant terms, including any AI-assistance restrictions.
2. The author supplied passing Daml build, test and local Canton sandbox output. Review [the verification record](verification/DAML_VERIFICATION.md) and optionally add original logs or screenshots. Confirm the tested local source matches the packaged source; no original DAR or screenshots are supplied. Neither run proves distributed privacy or production readiness.
3. Create an EMPTY public repository named `canton-coordination-gap` on GitHub (no initial README, license or gitignore). From the extracted project directory in PowerShell:

```powershell
git init -b main
git add .
git commit -m "Publish reproducible coordination gap research"
git remote add origin https://github.com/YOUR_USERNAME/canton-coordination-gap.git
git push -u origin main
```

4. In GitHub repository Settings → Pages → Build and deployment → Deploy from a branch → main → /docs → Save. Check the URL reported by GitHub. Open the explorer and run the three-party example and the research-average example (5 units, cycle-enriched, all available: 12.72%, 32.99%, 63.45%).
5. Add the actual public repository and explorer URLs to your publication. The relative links in the repository article are for repository readers. If copying to an external publisher, replace relative links and upload the actual figures. Do not publish the placeholder disclosure. No publication or deployment has yet occurred.
6. Publish the original work within the grant publication window; share the public link with @CantonFdn and #CantonResearchNov26 by December 4, subject to the official terms. Do not backdate publication or misrepresent test status.
