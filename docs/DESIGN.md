## Problem
Finding relevant job postings and then tailoring a resume and cover letter to 
those postings is tedious and time consuming work. 

## Milestones
1. Tailor a resume to a pasted job posting
2. Cover letter (reuses pieces from milestone 1)
3. Find and then rank job postings

M1 uses stages 1, 3, 5, 6, 7, 9, 10 (no filtering or scoring needed for a pasted posting)

## Goals
- Create a resume
    - Tailored to the relevant job posting, from the foundation of the master 
      resume
    - Optimize this resume for the qualities and skills that the job posting is 
      seeking
    - Tailor this resume to the key words mentioned in the job posting
    - The tailored resume covers at least 80% of the postings must-have skills 
      that I actually have

- Create a cover letter
    - No longer than one page
    - Information in the top matching the example cover letter structure from 
      examples/cover-letter.md
    - Always connect a real experience to a specific requirement

- Find relevant jobs
    - Title similar to what I'm looking for
    - Location within the bounds set by me
    - Experience level matching my experience
    - Remote/hybrid/in-person that matches my preference

## Non-goals
- Never submit an application
- Never scrape sites whose terms forbid it (LinkedIn, Indeed)
- Never make up new experience or projects just to meet a criteria in the 
  job posting (for resume and cover letter)

## Format requirements
Always include: at least one experience, education, at least one project,
and at least one of (skills, technologies, certifications, languages)

Optional: summary

Max length: 1 page (enforced in stage 7: max 14 bullets total, max 150 characters per bullet)

## Stages
| # | Stage | Input | Output | Code / LLM call / Agent |
|---|---|---|---|---|
| 1 | Get postings | pasted posting file (M1) or job board API (M3) | list of postings (title, company, location, url, text) | Code |
| 2 | Filter out obvious misses | postings + my criteria (title, location, years, remote/on-site) | kept postings + reason for each rejection | Code |
| 3 | Extract requirements | one posting's text | must-haves, nice-to-haves, keywords, years required | LLM call |
| 4 | Score fit | requirements + master resume | score 0–100, matched, gaps, one-line reason | LLM call (threshold applied in code) |
| 5 | Load master resume | data/master-resume.yaml | Python objects (sections → bullets with IDs) | Code |
| 6 | Select and reword bullets | requirements + master resume | tailored bullets, each with its source ID | Agent (loops until coverage is good) |
| 7 | Check for fabrication and length | tailored resume + master resume | list of errors (empty = pass) | Code |
| 8 | Write cover letter | requirements, fit, tailored resume, template | cover letter text | LLM call + code for simple fields |
| 9 | Render the files | tailored resume + cover letter | .docx / PDF | Code |
| 10 | Hand to me for review | rendered files + fit notes | output/<date>_<company>_<title>/ folder | Code |

## The agent (stage 6)

Stage 6 is the only agent. It loops because the number of rounds needed
(reword → check coverage → swap bullets → re-check) varies per posting.

### Tools
| Tool | Purpose |
|---|---|
| get_requirements | Returns stage 3 output (must-haves, nice-to-haves, keywords) |
| list_resume_bullets | Returns master resume bullets with IDs, optionally filtered by tag |
| check_coverage | Given draft bullets, returns covered vs. missing must-haves (code, no LLM) |
| submit_resume | Final answer; runs the stage 7 checks. Errors go back to the agent to fix |

### Stopping
- Finishes when submit_resume passes the check
- Hard stop after N steps (set in config) so it can't loop forever

## Master resume format

**Decision:** The master resume lives in `data/master-resume.yaml`, not Word.
Every bullet has a stable, unique ID and a list of tags.

**Why:**
- Code can read YAML directly (stage 5), with no parsing of Word layouts.
- IDs make the fabrication check (stage 7) simple: every tailored bullet
  must name the ID it came from, and code checks that the ID exists.
- Tags let the agent find relevant bullets quickly (e.g. `tag="sql"`).

**Trade-offs:**
- I lose Word's visual layout. Stage 9 has to rebuild it from code.
- Two copies of my resume could drift apart. Fix: the YAML is the only
  source of truth; I render my general resume from it too.

**ID rules:**
- Format: `<section>-<short-name>-<number>`, e.g. `exp-head-lifeguard-1`
- Never renumber or reuse an ID once it exists. Add new ones at the end.

**Structure:** see [examples/master-resume.example.yaml](../examples/master-resume.example.yaml)