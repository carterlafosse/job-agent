# job-agent

A Python pipeline with an AI agent that tailors my resume and cover letter to job postings, and later finds the postings too.

> **Status:** Design complete, building milestone 1.

## How it works

A mostly deterministic pipeline with one agentic step:

1. **Extract** requirements from a job posting (one LLM call)
2. **Tailor** the resume: an agent selects and rewords bullets from my master resume, checking keyword coverage as it goes
3. **Check** every tailored bullet against the master resume, so nothing is made up (plain code, no LLM)
4. **Render** a one-page resume and a cover letter into a folder for me to review

It never submits applications. A human reviews everything.

## Milestones

- [ ] M1: Tailor a resume to a pasted job posting
- [ ] M2: Cover letter
- [ ] M3: Find and rank job postings

## Docs

- [Design doc](docs/DESIGN.md): stages, decisions and trade-offs
- [Example master resume](examples/master-resume.example.yaml)

## Tech

Python · Claude API · YAML