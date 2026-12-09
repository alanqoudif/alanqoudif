# Setup checklist

Use this order. The README is only one layer; the profile fields, pinned repositories, repository metadata, and personal website must tell the same story.

## 1. Back up the current profile

Download or copy the current files from `alanqoudif/alanqoudif` before replacing them.

## 2. Upload the profile files

Copy these files to the root of the public profile repository `alanqoudif/alanqoudif`:

```text
README.md
README.ar.md
assets/
  hero-dark.svg
  hero-light.svg
  building-dark.svg
  building-light.svg
.github/workflows/snake.yml
```

The SVGs are generated; the contribution snake is built by `snake.yml` into the `output` branch on every push and daily.

## 3. Set the public profile identity

Use the following values in GitHub → Settings → Public profile.

**Name**

```text
Faisal Al Anqoudi
```

**Bio**

```text
Omani AI product builder & Co-Founder of Nuqta Technologies. Building Arabic-first agentic AI, enterprise automation and open-model infrastructure.
```

**Company**

```text
@nuqtai
```

**Location**

```text
Muscat, Oman
```

**Website**

```text
https://anqoudi.com
```

Before publishing, confirm that `Co-Founder & CEO` is the exact professional title you want used everywhere. If the correct title is `Founder & CEO`, change it consistently in the README, website, LinkedIn, and event bios.

## 4. Configure the profile repository

Open the repository sidebar settings and use:

**Description**

```text
Faisal Al Anqoudi — Omani AI product builder building Arabic-first agentic AI, enterprise automation and open-model infrastructure from Muscat, Oman.
```

**Website**

```text
https://anqoudi.com
```

**Topics**

```text
faisal-al-anqoudi
oman
omani-developer
omani-founder
arabic-ai
agentic-ai
ai-engineering
enterprise-ai
ai-automation
open-source-llm
vllm
cybersecurity
nuqta
mibyan
muscat
```

## 5. Replace “Popular repositories” with intentional pins

From the profile page, select **Customize your pins** and pin the strongest public proof in this order:

1. `macdoctor`
2. `Omani-Legal-AI-Assistant`
3. `SmartMap`
4. A public Mibyan product/case-study repository
5. An open-model serving/vLLM repository
6. An Arabic agentic-AI reference repository

Do not pin repositories with temporary names, empty descriptions, weak READMEs, or unfinished demos.

## 6. Make genuine activity visible

If most development happens in private repositories, open **Contribution settings** above the contribution calendar and enable **Private contributions**. GitHub will show anonymized counts without exposing repository details.

Also verify that the email used in local Git commits is connected to the GitHub account. Contributions may not appear when commit authorship does not match an email associated with the account or when work remains outside qualifying branches.

Useful checks:

```bash
git config --global user.name
git config --global user.email
git log -1 --format='%an <%ae>'
```

## 7. Upgrade the three immediate public repositories

Apply the descriptions and topics in `PINNED-REPOSITORIES.md`. Add a custom social preview, clear screenshots, a concise architecture section, a license, and the exact author line:

```text
Created by Faisal Al Anqoudi
```

## 8. Connect the entity on anqoudi.com

Use the recommendations in `WEBSITE-SEO.md` and the JSON-LD in `person-schema.jsonld`. Keep the full name, Arabic name, title, company, location, profile image, and descriptions consistent.

## 9. What to avoid initially

Do not fill the profile with trophy cards, streak counters, contribution snakes, or a wall of badges. Add one optional activity module later only when it strengthens the evidence. The default profile should feel like a founder/product command center, not a developer-template collection.

## 10. Final quality check

- Open the profile in dark and light mode.
- Test every link.
- Test the Arabic page.
- Verify the mobile layout.
- Confirm the exact title and company naming.
- Confirm the pinned repository order.
- Search the exact name and target phrases again after indexing.

## Pinned repositories

Pin these six, in this order (profile → Customize your pins):

1. macdoctor
2. SkillRewind
3. Adi
4. Omani-Legal-AI-Assistant
5. ExamMode
6. SmartMap

Each has a matching social preview in `social-previews/<repo>.png` (1280×640). Upload it under the repo's Settings → General → Social preview. Regenerate with `python3 scripts/generate-social-previews.py social-previews`, then render each SVG to PNG with headless Chrome at 1280×640.
